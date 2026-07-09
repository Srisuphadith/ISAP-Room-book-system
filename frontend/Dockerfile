FROM node:20-alpine

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . .

# เปิดพอร์ตของ Vite
EXPOSE 5173

# สั่งรัน Vite dev server และระบุ --host เพื่อให้เข้าถึงจากภายนอกคอนเทนเนอร์ได้
CMD ["npm", "run", "dev", "--", "--host"]
