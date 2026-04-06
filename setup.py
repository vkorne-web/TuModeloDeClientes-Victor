# setup.py
from setuptools import setup, find_packages

setup(
    name="modelo_clientes",
    version="1.0.0",
    author="Victor",
    author_email="tuemail@example.com",
    description="Paquete para modelar clientes en una página de compras - Incluye sistema de autenticación",
    long_description=open("README.md", "r", encoding="utf-8").read() if __import__("os").path.exists("README.md") else "",
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)