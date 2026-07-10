from setuptools import setup, find_packages

setup(
    name='mcqgenerator',
    version='0.0.1',
    author='Manoj Kumar M',
    author_email='manojkumarmiriyala34@gmail.com',
    install_requires=["langchain_ollama", "langchain", "streamlit", "python_dotenv", "PyPDF2"],
    packages=find_packages()
)