## tools need before starting

1. install pip-tools by doing pip install pip-tools
2. run pip-sync on your command line 
3.  run the dummy_db.py if you want to run it locally
4. create a .env file where you need to put :
   - AZURE_OPENAI_API_VERSION = (version of model)
   - AZURE_OPENAI_ENDPOINT= (endpoint url)
   - DEPLOYMENT_NAME= (model name)
   - USE_AZURE=(False or True) pick one of them
   - USE_DUMMY=(False or True) pick one of them

note: model uses entra id so you cannot use api-key

## How to run app
uvicorn app:app --reload  is to run the app locally 

## How to update typescript and convert it js
updating typescript code:
npx -p typescript tsc UI/src/app.ts --target es6 --outDir UI/