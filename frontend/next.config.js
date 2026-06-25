/** @type {import('next').NextConfig} */
const nextConfig = {
  env: {
    BACKEND_API_URL: process.env.BACKEND_API_URL || 'http://localhost:8000',
  },
  // Enable standalone output for Docker
  output: 'standalone',
}

module.exports = nextConfig
