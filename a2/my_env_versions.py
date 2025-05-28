import sys
import pkg_resources

# Print Python version
print("Python version:")
print(sys.version)

# List of packages to check
packages = [
    'jupyterlab', 'pandas', 'pandas_datareader', 'numpy', 'matplotlib',
    'sklearn', 'django', 'tensorflow', 'scipy', 'keras', 'seaborn',
    'opencv-python', 'nltk', 'statsmodels'
]

# Print package versions
for package in packages:
    try:
        version = pkg_resources.get_distribution(package).version
        print(f"{package}: {version}")
    except:
        print(f"{package}: Not installed")
