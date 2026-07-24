import {
  UploadCloud,
  ScanSearch,
  GitMerge,
  FileCheck2,
} from "lucide-react";

const steps = [
  {
    icon: UploadCloud,
    title: "Upload Documents",
    description:
      "Upload your Insurance Policy, Registration Certificate, and Driving License.",
  },
  {
    icon: ScanSearch,
    title: "AI Extracts Data",
    description:
      "The system extracts important information from each uploaded document.",
  },
  {
    icon: GitMerge,
    title: "Merge & Validate",
    description:
      "Information from all documents is merged and validated for consistency.",
  },
  {
    icon: FileCheck2,
    title: "Generate Report",
    description:
      "Download a professionally formatted survey report in just a few seconds.",
  },
];

export default function HowItWorks() {
  return (
    <section className="bg-slate-50 py-20">
      <div className="mx-auto max-w-7xl px-6">

        {/* Heading */}
        <div className="text-center">
          <h2 className="text-4xl font-bold text-slate-900">
            How It Works
          </h2>

          <p className="mx-auto mt-4 max-w-2xl text-lg text-slate-600">
            Generate your survey report in four simple steps.
          </p>
        </div>

        {/* Steps */}
        <div className="mt-16 grid gap-8 md:grid-cols-4">

          {steps.map((step, index) => {
            const Icon = step.icon;

            return (
              <div
                key={step.title}
                className="relative rounded-xl bg-white border border-slate-200 p-8 text-center shadow-sm hover:shadow-lg transition"
              >
                {/* Step Number */}
                <div className="absolute -top-4 left-1/2 -translate-x-1/2 flex h-8 w-8 items-center justify-center rounded-full bg-blue-600 text-sm font-bold text-white">
                  {index + 1}
                </div>

                {/* Icon */}
                <div className="mx-auto mt-4 flex h-16 w-16 items-center justify-center rounded-full bg-blue-100">
                  <Icon className="h-8 w-8 text-blue-600" />
                </div>

                {/* Title */}
                <h3 className="mt-6 text-xl font-semibold text-slate-900">
                  {step.title}
                </h3>

                {/* Description */}
                <p className="mt-3 text-slate-600 leading-7">
                  {step.description}
                </p>
              </div>
            );
          })}

        </div>
      </div>
    </section>
  );
}