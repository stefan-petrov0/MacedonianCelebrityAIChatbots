# Macedonian Chatbot Platform

A Flask-based platform for creating and interacting with Macedonian-themed chatbots powered by OpenAI.

---

## Versions Used

```txt
Python==3.13.0  
Flask==3.1.0  
Flask-SQLAlchemy==3.1.1  
PyMuPDF==1.26.3  
Werkzeug==3.1.3  
python-dotenv==1.1.1  
openai==1.53.0  
```

---

## Launching the App

1. **Create a `.env` file**

   In the `/Flask` directory, create a `.env` file based on `.env.example`.

2. **Set up the database**

   Create a local database named:

   ```
   chatbots_db
   ```

3. **Initialize the database**

   Run:

   ```bash
   python ./Flask/create_db.py
   ```
   
   or

   ```bash
   python3 ./Flask/create_db.py
   ```


4. **Run the application**

   Use one of the following commands depending on your system:

   ```bash
   python ./Flask/app.py
   ```

   or

   ```bash
   python3 ./Flask/app.py
   ```

5. **(Optional) Run the seeders**

   Populate the database.

   Use one of the following commands depending on your system:

   ```bash
   python ./Flask/seed_data.py
   ```

   or

   ```bash
   python3 ./Flask/seed_data.py
   ```
6. **Open in browser**

   Visit:

   ```
   http://127.0.0.1:5000/home
   ```