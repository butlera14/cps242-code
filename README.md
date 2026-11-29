# CPS242 - Webapp Development - Anastasia Butler Rental System
## Installation Guide

### Prerequisites to Run
1. Installation of [Python](https://www.python.org/downloads/) (you can check with ``python --version
``)
2. Must have pip installed (``python -m pip install --upgrade pip``)
3. Within \cps242-code\ must run ``python -m venv venv`` then activate the environment (you can navigate to the folder through ``)
3. Within \cps242-code\ must run ``python -m venv venv`` (you can navigate to the folder through ``cd "DRIVE:\...\cps242-code\``)
4. Activate the environment through ``source venv/bin/activate`` on Linux/macOS or ``venv\Scripts\activate`` on Windows
5. Install Django (``pip install Django
``)

### How to Run
1. ``cd "DRIVE:\...\cps242-code\rentalSystem``

If you wish to just view the site  

2. ``python manage.py runserver``
3. 4. http://127.0.0.1:8000/

  
If you wish to view admin portal  

2. ``python manage.py createsuperuser``
3. follow the prompts to make an admin account
4. ``python manage.py runserver``
5. http://127.0.0.1:8000/admin/
6. login with inputted credentials
