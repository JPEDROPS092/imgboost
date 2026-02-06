from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name='imgboost',
    version='0.1.0',
    author='ImgBoost Team',
    description='CLI profissional para melhorar qualidade de imagens usando IA e OpenCV',
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/imgboost",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.8',
    install_requires=[
        'opencv-python>=4.8.0',
        'numpy>=1.24.0',
        'click>=8.1.0',
        'tqdm>=4.66.0',
        'Pillow>=10.0.0',
        'scikit-image>=0.21.0',
        'torch>=2.0.0',
        'torchvision>=0.15.0',
    ],
    entry_points={
        'console_scripts': [
            'imgboost=imgboost.cli:cli',
        ],
    },
)
