from setuptools import setup, find_packages

setup(
    name="health-tip-chatbot",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "speechrecognition>=3.10.0",
        "pyttsx3>=2.90",
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.2",
        "googlesearch-python>=1.2.3",
    ],
)