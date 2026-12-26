# aurora-stay-qna
Aurora RAG

CodeSpace deployment
cd backend
docker build -t aurora-backend .
cd ../frontend
docker build -t aurora-frontend .

git pull origin main

cd backend && docker build -t aurora-backend .      # if any file changes push the code and run this command
docker rm -f backend
docker run --name backend --network host -e OPENAI_API_KEY="$OPENAI_API_KEY" -e OPENAI_API_BASE="$OPENAI_API_BASE" aurora-backend

cd frontend && docker build -t aurora-frontend .    # if any file changes push the code and run this command
docker rm -f frontend
docker run --name frontend --network host aurora-frontend
