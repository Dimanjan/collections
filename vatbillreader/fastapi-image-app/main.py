import os
import uuid
import base64
import shutil
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse

# Set your OpenAI API key
# You can also set OPENAI_API_KEY as an environment variable: 
#    export OPENAI_API_KEY="YOUR_KEY"
from openai import OpenAI

client = OpenAI()

app = FastAPI()

# Create a directory to store uploaded images if it doesn't exist
UPLOAD_DIR = "uploaded_images"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def encode_image_to_base64(file_path: str) -> str:
    """
    Opens an image file and returns its contents as a base64-encoded string.
    """
    with open(file_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode("utf-8")
    return encoded_string


@app.post("/analyze-image")
async def analyze_image(file: UploadFile = File(...)):
    """
    Uploads an image, saves it to 'uploaded_images/' directory,
    then sends a request to the OpenAI ChatCompletion API asking
    what is in the image.
    """
    # Validate file type (optional: you can add your own checks)
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Uploaded file is not an image.")

    # Create a unique file name and save the image
    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save image: {e}")

    # Encode the saved image as base64
    base64_image = encode_image_to_base64(file_path)

    # Prepare the message for the ChatCompletion
    # Note: "gpt-4o-mini" is used as an example model. 
    # Replace with a valid model that can interpret images if supported.
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "This is a VAT bill. Read all the details. The text may be in english or in nepali language but no other language. Give the response in structured html format."},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                        },
                    ],
                }
            ],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OpenAI API error: {e}")

    # Extract the completion text (if provided by the API)
    if not response.choices:
        return JSONResponse(content={"error": "No response from OpenAI."}, status_code=500)

    answer = response.choices[0].message.content

    return answer


@app.get("/", response_class=HTMLResponse)
def home():
    """
    Serve a simple HTML page with an image upload button.
    Once the image is uploaded, display the response result.
    """
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Image Analysis</title>
    </head>
    <body>
        <h1>Upload an image to analyze</h1>
        <input type="file" id="imageInput" accept="image/*" />
        <button onclick="uploadImage()">Analyze Image</button>
        <pre id="result" style="white-space: pre-wrap; margin-top: 20px; font-family: monospace;"></pre>

        <script>
            async function uploadImage() {
                const fileInput = document.getElementById('imageInput');
                if (!fileInput.files.length) {
                    alert('Please select an image first.');
                    return;
                }

                const file = fileInput.files[0];
                const formData = new FormData();
                formData.append('file', file);

                try {
                    const response = await fetch('/analyze-image', {
                        method: 'POST',
                        body: formData
                    });

                    if (!response.ok) {
                        const errorText = await response.text();
                        document.getElementById('result').textContent = 'Error: ' + errorText;
                    } else {
                        const data = await response.json();
                        const parser = new DOMParser();
                        const doc = parser.parseFromString(data, "text/html");
                        document.getElementById('result').appendChild(doc.body);
                    }
                } catch (error) {
                    document.getElementById('result').textContent = 'Error: ' + error;
                }
            }
        </script>
    </body>
    </html>
    """
    return html_content
