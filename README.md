## **Description**

This repository contains a Python POM framework for automated testing of Web application. The framework is designed to provide a structured and organized approach to Page object testing, making it easy to write, execute, and manage tests with POM.

## **Features**

## **Table of Contents**
- [Pre-Requitesites](#Pre-Requitesites)
- [Technology](#Technology_used_in_Framework)
- [Installation](#Installation)
- [Execution](#Execution)
- [Framework Structure](#Fmework_Structure)

## Pre-Requisite
### *Required tools for the project*

- Python
- Selenium
- Webdriver_manager
- Config
- Pages


## Technology_used_in_Framework
#### AUTOMATION:
- `Python`
- `Selenuim`
- `Pyest`

#### REPORTING TOOL :


#### FRAMEWORK DESIGN PATTERN :
- `Page Object Model(POM)`

#### OS for Execution on Local:
- `Windows or Mac`

#### OS for Execution on CI/CD:
- `Windows or Mac`

**Note:** 
##### Please make sure you have all technologies in your local machine installed or configured.

## Installation
### To Clone this repository to a local directory
Commands to clone and run the test cases<br />
- #### git clone: 
`https://github.com/shashi2990/Juice-Web.git`

This command clone this repository to your local VS code.
- #### Install the dependencies mentioned in prerequisite
    
    Run the following command and it will install all the packages listed in requirement.txt file
      
        pip install -r requirement.txt

## Execution

#### To run test 
        pytest tests/test_juice_shop.py
        


## Github_Workflow_File 
This repository contains a CI/CD pipeline for automated testing of Python APIs using Behave and generating Allure reports. The pipeline is configured to run on every push to the "main" branch, and it performs the following steps:

#### *Set up Python:*
Sets up the Python environment using the actions/setup-python action, specifying the Python version to use as 3.8.9.

#### *Install Dependencies:* 
Upgrades pip and installs the dependencies listed in the requirement.txt file using the pip command.

### **Usage**
#### To use the CI/CD workflow in your own project, follow these steps:

- Create a .github/workflows directory in the root of the GitHub repository, if it doesn't already exist.

- Copy the contents of the api.yml file from this repository into a new file with the same name (api.yml) in the .github/workflows directory of the repository.

- Commit and push the changes to the repository.

- The CI/CD workflow will now be automatically triggered to run on every push or pull request to the master branch of the repository.


## Authorized test target

The default target is the isolated local Juice Shop at `http://127.0.0.1:3000/`.
Set `JUICE_SHOP_BASE_URL` to an HTTP(S) application base URL if needed.
Non-loopback targets require explicit opt-in using
`JUICE_SHOP_ALLOW_EXTERNAL_TARGET=true`. Use this only for an environment you are authorized to test;
the registration test creates a user. The opt-in does not establish that permission.
URLs with embedded credentials, queries or fragments are rejected.
Do not put production credentials or targets in version control.
This check validates the initial URL; it does not restrict browser redirects.

Run target configuration tests without a browser or test dependencies:

    python -m unittest discover -s offline_tests -v

The target configuration workflow runs these offline checks and uploads their output.
