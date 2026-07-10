from setuptools import setup, find_packages

setup(
    name="mcqgenerator",
    version="0.0.1",
    author="Manoj Kumar M",
    author_email="manojkumarmiriyala34@gmail.com",

    package_dir={"": "src"},
    packages=find_packages(where="src"),

    install_requires=[
        "langchain_ollama",
        "langchain",
        "streamlit",
        "python-dotenv",
        "PyPDF2",
        "huggingface_hub",
        "langchain_huggingface",
    ],
)