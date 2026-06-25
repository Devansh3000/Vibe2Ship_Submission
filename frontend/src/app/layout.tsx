// Root layout for the application

import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';

const inter = Inter({ subsets: ['latin'] });

export const metadata: Metadata = {
  title: 'Last-Minute Life Saver',
  description: 'AI-powered productivity companion for deadline management',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className={inter.className}>
        <div className="min-h-screen bg-gray-50">
          <header className="bg-white shadow-sm border-b">
            <div className="max-w-7xl mx-auto px-4 py-4">
              <h1 className="text-2xl font-bold text-gray-900">
                ⏰ Last-Minute Life Saver
              </h1>
              <p className="text-sm text-gray-600">
                AI-Powered Productivity Companion
              </p>
            </div>
          </header>
          <main className="max-w-7xl mx-auto px-4 py-8">
            {children}
          </main>
          <footer className="bg-white border-t mt-auto">
            <div className="max-w-7xl mx-auto px-4 py-4 text-center text-sm text-gray-600">
              Built for Vibe2Ship Hackathon | Powered by Google Gemini AI
            </div>
          </footer>
        </div>
      </body>
    </html>
  );
}
