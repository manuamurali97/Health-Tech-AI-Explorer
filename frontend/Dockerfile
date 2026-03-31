FROM node:20

WORKDIR /app

# Copy dependencies first
COPY package*.json ./

RUN npm install

# Copy frontend code
COPY . .

EXPOSE 5173

CMD ["npm", "run", "dev", "--", "--host"]