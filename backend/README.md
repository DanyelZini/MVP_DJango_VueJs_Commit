source venv/bin/activate

pip install -r requirements.txt

django-admin startproject config .
python manage.py startapp accounts
python manage.py startapp game
