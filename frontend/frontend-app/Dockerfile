# Dockerfile for Frontend (React app)
FROM node:18-slim

# Set working directory
WORKDIR /app

# Copy package.json and install dependencies
COPY package.json package-lock.json ./
RUN npm install

# Copy the rest of the app
COPY . .

# Expose the port that the app runs on
EXPOSE 5173

# Run the app
CMD ["npm", "run", "dev"]
