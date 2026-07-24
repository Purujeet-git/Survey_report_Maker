"use client";

import { Mail, Phone, MapPin } from "lucide-react";

export default function ContactPage() {
  return (
    <main className="min-h-screen bg-slate-50 py-20">
      <div className="mx-auto max-w-4xl px-6">

        <div className="text-center">
          <h1 className="text-5xl font-bold text-slate-900">
            Contact Us
          </h1>

          <p className="mt-6 text-lg text-slate-600">
            We'd love to hear from you. Feel free to reach out if you have
            questions, feedback, or need support.
          </p>
        </div>

        <div className="mt-16 rounded-2xl bg-white p-10 shadow-sm border border-slate-200">

          <div className="space-y-8">

            <div className="flex items-center gap-5">
              <Mail className="text-blue-600" />
              <span>support@surveyreportmaker.com</span>
            </div>

            <div className="flex items-center gap-5">
              <Phone className="text-blue-600" />
              <span>+91 XXXXX XXXXX</span>
            </div>

            <div className="flex items-center gap-5">
              <MapPin className="text-blue-600" />
              <span>India</span>
            </div>

          </div>

        </div>
      </div>
    </main>
  );
}