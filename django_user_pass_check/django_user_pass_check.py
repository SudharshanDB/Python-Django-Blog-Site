import os

django_user = os.environ.get('DJANGO_USER')
django_pass = os.environ.get('DJANGO_PASS')

print(django_user)
print(django_pass)