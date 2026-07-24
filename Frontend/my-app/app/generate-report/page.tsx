"use client";

import React, { useState } from "react";
import { UploadCloud, FileText, CheckCircle, AlertCircle, Loader2 } from "lucide-react";

export default function Home() {
  const [policyFile, setPolicyFile] = useState<File | null>(null);
  const [rcFile, setRcFile] = useState<File | null>(null);
  const [dlFile, setDlFile] = useState<File | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!policyFile || !rcFile || !dlFile) {
      setError("Please upload all three documents before generating the report.");
      return;
    }
    setError(null);
    setIsLoading(true);
    setSuccess(false);

    try {
      const formData = new FormData();
      formData.append("policy_file", policyFile);
      formData.append("rc_file", rcFile);
      formData.append("dl_file", dlFile);

      const API_URL = process.env.NEXT_PUBLIC_API_URL;


      const response = await fetch(`${API_URL}/api/report/generate`, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error("Failed to generate report. Server responded with an error.");
      }

      // Download the file
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "Survey_Report.docx";
      document.body.appendChild(a);
      a.click();
      a.remove();
      window.URL.revokeObjectURL(url);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || "An unexpected error occurred.");
    } finally {
      setIsLoading(false);
    }
  };

  const FileUploadCard = ({
    title,
    description,
    file,
    setFile,
    id
  }: {
    title: string;
    description: string;
    file: File | null;
    setFile: (file: File | null) => void;
    id: string;
  }) => (
    <div className="relative group rounded-2xl border border-white/20 bg-white/10 p-6 backdrop-blur-md transition-all hover:bg-white/20 hover:shadow-2xl hover:-translate-y-1">
      <input
        type="file"
        id={id}
        className="hidden"
        accept=".pdf,.jpg,.jpeg,.png"
        onChange={(e) => {
          if (e.target.files && e.target.files[0]) {
            setFile(e.target.files[0]);
          }
        }}
      />
      <label htmlFor={id} className="flex cursor-pointer flex-col items-center justify-center space-y-4 text-center">
        <div className={`rounded-full p-4 transition-colors ${file ? 'bg-green-500/20 text-green-300' : 'bg-blue-500/20 text-blue-300'}`}>
          {file ? <CheckCircle size={32} /> : <UploadCloud size={32} />}
        </div>
        <div>
          <h3 className="text-lg font-semibold text-white">{title}</h3>
          <p className="mt-1 text-sm text-gray-300">{file ? file.name : description}</p>
        </div>
      </label>
    </div>
  );

  return (
    <div className="min-h-screen bg-slate-950 bg-[radial-gradient(ellipse_80%_80%_at_50%_-20%,rgba(120,119,198,0.3),rgba(255,255,255,0))] font-sans text-white selection:bg-blue-500/30">
      <main className="container mx-auto max-w-5xl px-6 py-20">
        <div className="mb-16 text-center space-y-4">
          <div className="inline-flex items-center space-x-2 rounded-full border border-blue-500/30 bg-blue-500/10 px-4 py-1.5 text-sm font-medium text-blue-300 backdrop-blur-sm">
            <FileText size={16} />
            <span>AI-Powered Extraction</span>
          </div>
          <h1 className="bg-linear-to-r from-blue-100 via-blue-300 to-blue-500 bg-clip-text text-5xl font-extrabold tracking-tight text-transparent sm:text-6xl">
            Survey Report Maker
          </h1>
          <p className="mx-auto max-w-2xl text-lg text-gray-400">
            Upload your insurance policy, registration certificate, and driving license to instantly generate a comprehensive, AI-analyzed survey report.
          </p>
        </div>

        <form onSubmit={handleGenerate} className="space-y-12">
          <div className="grid gap-6 md:grid-cols-3">
            <FileUploadCard
              id="policy_file"
              title="Insurance Policy"
              description="Upload Policy PDF or Image"
              file={policyFile}
              setFile={setPolicyFile}
            />
            <FileUploadCard
              id="rc_file"
              title="Registration Certificate"
              description="Upload RC PDF or Image"
              file={rcFile}
              setFile={setRcFile}
            />
            <FileUploadCard
              id="dl_file"
              title="Driving License"
              description="Upload DL PDF or Image"
              file={dlFile}
              setFile={setDlFile}
            />
          </div>

          {error && (
            <div className="flex items-center space-x-3 rounded-xl border border-red-500/30 bg-red-500/10 p-4 text-red-200 backdrop-blur-md">
              <AlertCircle size={20} className="text-red-400" />
              <p>{error}</p>
            </div>
          )}

          {success && (
            <div className="flex items-center space-x-3 rounded-xl border border-green-500/30 bg-green-500/10 p-4 text-green-200 backdrop-blur-md">
              <CheckCircle size={20} className="text-green-400" />
              <p>Report generated and downloaded successfully!</p>
            </div>
          )}

          <div className="flex justify-center pt-8">
            <button
              type="submit"
              disabled={isLoading || (!policyFile && !rcFile && !dlFile)}
              className="group relative flex h-14 w-full max-w-sm items-center justify-center space-x-2 overflow-hidden rounded-full bg-blue-600 px-8 text-lg font-medium text-white transition-all hover:bg-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-400 focus:ring-offset-2 focus:ring-offset-slate-950 disabled:cursor-not-allowed disabled:opacity-50 sm:w-auto"
            >
              {isLoading ? (
                <>
                  <Loader2 className="animate-spin" size={24} />
                  <span>Generating Report...</span>
                </>
              ) : (
                <>
                  <FileText size={24} className="transition-transform group-hover:scale-110" />
                  <span>Generate Survey Report</span>
                </>
              )}
            </button>
          </div>
        </form>
      </main>
    </div>
  );
}