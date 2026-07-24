import { FileText, BrainCircuit, ShieldCheck } from "lucide-react";

const features = [
  {
    icon: FileText,
    title: "Survey Report Generation",
    description:
      "Generate professional vehicle survey reports by uploading Insurance Policy, Registration Certificate, and Driving License documents.",
  },
  {
    icon: BrainCircuit,
    title: "AI-Powered Extraction",
    description:
      "Automatically extract and organize important information from uploaded documents, reducing manual effort and improving efficiency.",
  },
  {
    icon: ShieldCheck,
    title: "Accurate & Reliable",
    description:
      "Designed to streamline the survey process while maintaining accuracy and consistency in generated reports.",
  },
];

export default function AboutPage() {
  return (
    <main className="min-h-screen bg-slate-50 py-20">
      <div className="mx-auto max-w-6xl px-6">

        <div className="text-center">
          <h1 className="text-5xl font-bold text-slate-900">
            About Survey Report Maker
          </h1>

          <p className="mx-auto mt-6 max-w-3xl text-lg text-slate-600 leading-8">
            Survey Report Maker is an AI-powered platform built to simplify
            vehicle survey documentation. It automates document extraction,
            organizes important information, and generates standardized survey
            reports and billing sheets, helping surveyors save time and reduce
            manual work.
          </p>
        </div>

        <div className="mt-16 grid gap-8 md:grid-cols-3">
          {features.map((feature) => {
            const Icon = feature.icon;

            return (
              <div
                key={feature.title}
                className="rounded-xl bg-white p-8 shadow-sm border border-slate-200"
              >
                <div className="mb-5 flex h-14 w-14 items-center justify-center rounded-full bg-blue-100">
                  <Icon className="text-blue-600" />
                </div>

                <h3 className="text-xl font-semibold">
                  {feature.title}
                </h3>

                <p className="mt-4 text-slate-600 leading-7">
                  {feature.description}
                </p>
              </div>
            );
          })}
        </div>

      </div>
    </main>
  );
}