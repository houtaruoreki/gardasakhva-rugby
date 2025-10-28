#!/usr/bin/env python
"""
Simple script to generate a Django SECRET_KEY
Run: python generate_secret_key.py
"""
from django.core.management.utils import get_random_secret_key

print("Generated SECRET_KEY:")
print(get_random_secret_key())
