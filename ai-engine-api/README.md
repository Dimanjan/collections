This project contains:
- FastAPI endpoints for serving AI model predictions. 
- sample sklearn code to calculate new models(.pkl files) from sample data. this code can be scheduled for updating the .pkl files as new data points are available
- marketing email with openai api call

### Requirements
- `pip` (for installing dependencies)
- `FastAPI` for the web framework
- `Uvicorn` for the ASGI server
- `pandas` for data manipulation
- `numpy` for data manipulation
- `scikit-learn` machine learning library
- `python-dotenv` to read `.env` variables
- `openai` to communicate with openai api for LLM response


install dependencies:
`pip install -r requirements.txt`

`.env` variables:
`OPENAI_API_KEY="api-secret-key"`

### Important
change CORS to not allow requests from any sites in production from `main.py` file! It is currently set to allow from anywhere


## run the application:
`uvicorn main:app --reload`

In local machin, This code was tested was tested on:
`Python 3.13.0`

virtual envirinment `source venv/bin/activate` was setup to run python imports for collaboartive filtering on macos

Example API call with curl:
```
curl -X POST http://127.0.0.1:8000/recommend \
     -H "Content-Type: application/json" \
     -d '{
           "customer_name": "ARANGAN FASHIONS",
           "num_recommendations": 5
         }'
```

```
Example customer names:
"AANCHOL","ABBI COLLECTION ","ABDUL RAHMAN(SINGAPORE)","ADDVEN SOLUTIONS PRIVATE LIMITED","AKASH KAUSHAL","ALAMELOO(MALA)","AMANI CONCEPT TRADING LLC (KAPDA)","AMBIKA SYAM SUNDAR","ANJU BHARATI","ANU RANJANI ANPALAGAN","ARANGAN FASHIONS","ARKH FASHION","ARKH FASHION BOUTIQUE PTY LTD","ARUNA DEVI","AVIN  ","Aug-21","BANUJA RASAKODY",...
```

Example Marketing Email (based on openai api) call with curl:
```
curl -X 'POST' \
  'http://127.0.0.1:8000/generate-marketing-email/' \
  -H 'Content-Type: application/json' \
  -d '{
    "customer_name": "Man Kumar",
    "customer_behavior": "Man Kumar has recently purchased a smartwatch and has been browsing for fitness accessories.",
    "recommended_products": ["Running Shoes", "Yoga Mat", "Wireless Earbuds"]
  }'
```

`/marketing` url:

This url serves the marketing.html file in the static folder. 
![Marketing Image](app/static/images/marketing.png)

