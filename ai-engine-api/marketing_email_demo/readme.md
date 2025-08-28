### change the following in html document appropriately:
```
const response = await fetch('http://127.0.0.1:8000/generate-marketing-email/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            });
```

modify `on_behalf` parameter in `main.py` to change who the email is written on behalf of

### Email Demo:
This is a simple demo to showcase the usase of marketing email generator. it is not served through fastapi. just open the marketing_email_demo/index.file in any browser directly and test it. the CORS policy for fastapi is set to allow requests from anywhere. remember to change that in production

![Screenshot](https://i.ibb.co/LRfVXzQ/Screenshot-2024-11-29-at-17-12-56.png)
