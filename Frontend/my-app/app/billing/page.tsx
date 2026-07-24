"use client";

import { useState } from "react";
import {
  UploadCloud,
  FileSpreadsheet,
  CheckCircle,
  AlertCircle,
  Loader2,
} from "lucide-react";

export default function BillingPage() {
  const [estimateFile, setEstimateFile] =
    useState<File | null>(null);

  const [loading, setLoading] =
    useState(false);

  const [success, setSuccess] =
    useState(false);

  const [error, setError] =
    useState("");

  const handleGenerate = async (
    e: React.FormEvent
  ) => {
    e.preventDefault();

    if (!estimateFile) {
      setError("Please upload an estimate first.");
      return;
    }

    setLoading(true);
    setSuccess(false);
    setError("");

    try {
      const formData = new FormData();

      formData.append(
        "estimate_file",
        estimateFile
      );

      const API_URL = process.env.NEXT_PUBLIC_API_URL;

      const response =
        await fetch(
            `${API_URL}/api/billing/generate`,
          {
            method: "POST",
            body: formData,
          }
        );

      if (!response.ok) {
        throw new Error(
          "Failed to generate billing Excel."
        );
      }

      const blob =
        await response.blob();

      const url =
        window.URL.createObjectURL(blob);

      const a =
        document.createElement("a");

      a.href = url;
      a.download = "Billing.xlsx";

      document.body.appendChild(a);

      a.click();

      a.remove();

      window.URL.revokeObjectURL(url);

      setSuccess(true);
    } catch (err: any) {
      setError(
        err.message ||
          "Something went wrong."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50">

      <main className="mx-auto max-w-5xl px-6 py-20">

        {/* Heading */}

        <div className="mb-14 text-center">

          <div className="inline-flex items-center gap-2 rounded-full bg-blue-100 px-4 py-2 text-blue-700">

            <FileSpreadsheet size={18} />

            Billing Generator

          </div>

          <h1 className="mt-6 text-5xl font-bold text-slate-900">
            Generate Billing Excel
          </h1>

          <p className="mx-auto mt-5 max-w-2xl text-lg text-slate-600">
            Upload your garage estimate and generate a
            standardized Excel billing sheet instantly.
          </p>

        </div>

        <form
          onSubmit={handleGenerate}
          className="space-y-8"
        >

          {/* Upload Card */}

          <div className="rounded-2xl border border-slate-200 bg-white p-10 shadow-sm">

            <input
              id="estimate"
              type="file"
              accept=".pdf,.png,.jpg,.jpeg,.xlsx"
              className="hidden"
              onChange={(e) =>
                setEstimateFile(
                  e.target.files?.[0] ?? null
                )
              }
            />

            <label
              htmlFor="estimate"
              className="flex cursor-pointer flex-col items-center"
            >

              <div className="rounded-full bg-blue-100 p-5">

                <UploadCloud
                  className="text-blue-600"
                  size={34}
                />

              </div>

              <h3 className="mt-5 text-2xl font-semibold">
                Upload Garage Estimate
              </h3>

              <p className="mt-2 text-slate-500">
                PDF, Images or Excel
              </p>

              {estimateFile && (
                <div className="mt-6 rounded-lg bg-green-100 px-5 py-3 text-green-700">
                  {estimateFile.name}
                </div>
              )}

            </label>

          </div>

          {/* Error */}

          {error && (
            <div className="flex items-center gap-3 rounded-xl bg-red-50 p-4 text-red-600">
              <AlertCircle />
              {error}
            </div>
          )}

          {/* Success */}

          {success && (
            <div className="flex items-center gap-3 rounded-xl bg-green-50 p-4 text-green-700">
              <CheckCircle />
              Billing Excel generated successfully.
            </div>
          )}

          {/* Button */}

          <div className="flex justify-center">

            <button
              disabled={loading}
              className="flex items-center gap-3 rounded-xl bg-blue-600 px-10 py-4 text-lg font-semibold text-white transition hover:bg-blue-700 disabled:opacity-50"
            >

              {loading ? (
                <>
                  <Loader2 className="animate-spin" />
                  Generating...
                </>
              ) : (
                <>
                  <FileSpreadsheet />
                  Generate Billing Excel
                </>
              )}

            </button>

          </div>

        </form>

      </main>

    </div>
  );
}