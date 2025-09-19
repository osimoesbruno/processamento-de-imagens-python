from setuptools import setup, find_packages

setup(
    name="image_proceosimoes-image-processor",
    version="0.1.0",
    author="Bruno",
    author_email="brusantossimoes@gmail.com",
    description="Um pacote simples para processamento de imagens",
    long_description=open("README.md", "r", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/osimoesbruno/processamento-de-imagens-python",
    packages=find_packages(),
    install_requires=[
        "Pillow",
        "numpy"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
)
