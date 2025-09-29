
FROM node:18
WORKDIR /app
COPY package.json /app/
RUN npm install
COPY . /app/frontend
WORKDIR /app/frontend
ENV CHOKIDAR_USEPOLLING=true
