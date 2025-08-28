from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel
import pickle
import pandas as pd
from collections import Counter
from typing import List
import openai
from dotenv import load_dotenv
import os
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

# Load environment variables from the .env file
load_dotenv()

# Access the OpenAI API key from the environment
openai.api_key = os.getenv("OPENAI_API_KEY")

# Initialize the FastAPI app
app = FastAPI(
    title="Product Recommendation API",
    description="API to recommend products based on customer similarity.",
    version="1.0.0"  # You can set the version here
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the pivot table and similarity matrix at startup
try:
    with open('models/collaborative_filtering/customer_product_matrix.pkl', 'rb') as f:
        customer_product_matrix = pickle.load(f)
except FileNotFoundError:
    raise HTTPException(status_code=500, detail="Customer product matrix file not found.")

try:
    with open('models/collaborative_filtering/customer_similarity_matrix.pkl', 'rb') as f:
        customer_similarity_matrix = pickle.load(f)
except FileNotFoundError:
    raise HTTPException(status_code=500, detail="Customer similarity matrix file not found.")

# Define the request body model for recommendations
class RecommendationRequest(BaseModel):
    customer_name: str
    num_recommendations: int = 5

# Define the response model for recommendations
class RecommendationResponse(BaseModel):
    customer_name: str
    recommended_products: List[str]

def recommend_products(customer_name: str, num_recommendations: int = 5) -> List[str]:
    if customer_name not in customer_similarity_matrix.index:
        raise HTTPException(status_code=404, detail=f"Customer '{customer_name}' not found.")

    similar_customers = customer_similarity_matrix[customer_name].sort_values(ascending=False).index[1:]  # Exclude self
    product_counter = Counter()

    for customer in similar_customers:
        purchased_products = customer_product_matrix.loc[customer][customer_product_matrix.loc[customer] > 0].index.tolist()
        product_counter.update(purchased_products)

        if len(product_counter) >= num_recommendations * 2:
            # Fetch more to ensure uniqueness after exclusion
            break

    # Exclude products already purchased by the target customer
    target_purchased = customer_product_matrix.loc[customer_name][customer_product_matrix.loc[customer_name] > 0].index.tolist()
    for product in target_purchased:
        if product in product_counter:
            del product_counter[product]

    recommended = [product for product, _ in product_counter.most_common(num_recommendations)]
    return recommended

# Recommendation endpoint
@app.post("/recommend", response_model=RecommendationResponse)
def get_recommendations(request: RecommendationRequest):
    recommended = recommend_products(request.customer_name, request.num_recommendations)
    return RecommendationResponse(
        customer_name=request.customer_name,
        recommended_products=recommended
    )

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the Product Recommendation API. Use the /recommend endpoint to get product recommendations."}

# List customers endpoint
@app.get("/customers", response_model=List[str])
def list_customers():
    return customer_product_matrix.index.tolist()

# Status endpoint
@app.get("/status")
def get_status():
    return {"status": "API is running."}

#### OpenAI Integration ####

# Pydantic model to capture user input for marketing email
class MarketingEmailRequest(BaseModel):
    customer_name: str
    customer_behavior: str  # Behavior or preferences like purchase history, browsing habits, etc.
    recommended_products: List[str]  # A list of recommended products

# Helper function to call OpenAI API for generating the email
def generate_marketing_email(customer_name: str, customer_behavior: str, recommended_products: List[str], on_behalf: str = "TGI") -> str:
    prompt = f"""
    Write a personalized marketing email to the customer {customer_name} on behalf of {on_behalf} based on the following information:
    - Customer behavior: {customer_behavior}
    - Recommended products: {', '.join(recommended_products)}
    
    The email should be enticing, informative, and persuasive. It should highlight the recommended products in a way that aligns with the customer's behavior and preferences.
    Write the email content in less than 300 letters.
    """

    try:
        completion = openai.ChatCompletion.create(
            model="gpt-4",  # You can use gpt-4 or other versions too
            messages=[
                {"role": "system", "content": "You are a marketing copywriter."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )
        return completion.choices[0].message.content.strip()  # Correct response handling
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Marketing email generation endpoint
@app.post("/generate-marketing-email/", response_model=dict)
async def create_marketing_email(request: MarketingEmailRequest):
    email_content = generate_marketing_email(
        customer_name=request.customer_name,
        customer_behavior=request.customer_behavior,
        recommended_products=request.recommended_products
    )
    return {"marketing_email": email_content}

#### End OpenAI Integration ####
from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Serve marketing.html at /marketing    
@app.get("/marketing")
def get_marketing():
    BASE_DIR = Path(__file__).resolve().parent 
    marketing_file = BASE_DIR / 'app' / 'static' / 'marketing.html'
    if not marketing_file.exists():
        raise HTTPException(status_code=404, detail="Marketing page not found.")
    
    return FileResponse(marketing_file, media_type='text/html')

# Serve hardcoded HTML at /test
@app.get("/test")
def get_test_page():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Test Page</title>
    </head>
    <body>
        <h1>Welcome to the Test Page</h1>
        <p>This is a simple hardcoded HTML response.</p>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content, media_type="text/html")

#### Router Inclusion ####

# Import and include external API router
# Ensure that 'app/api.py' exists and contains a valid APIRouter instance named 'router'
try:
    from app.api import router as api_router
    app.include_router(api_router, prefix="/api")
except ImportError:
    print("Warning: 'app.api' module not found. Skipping router inclusion.")

#### End Router Inclusion ####

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)