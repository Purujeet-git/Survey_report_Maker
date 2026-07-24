import { Upload, BrainCircuit, FileCheck } from "lucide-react";

const features = [
  {
    icon: Upload,
    title: "Upload Documents",
    description:
      "Upload your Insurance Policy, Registration Certificate, and Driving License in PDF or image format.",
  },
  {
    icon: BrainCircuit,
    title: "AI Data Extraction",
    description:
      "Our AI extracts important details from your documents accurately, reducing manual work and saving time.",
  },
  {
    icon: FileCheck,
    title: "Generate Survey Report",
    description:
      "Merge the extracted information into a professional survey report ready for review and download.",
  },
];

export default function Features() {
  return (
    <section className="bg-white py-20">
      <div className="mx-auto max-w-7xl px-6">

        {/* Section Heading */}
        <div className="text-center">
          <h2 className="text-4xl font-bold text-slate-900">
            Everything You Need
          </h2>

          <p className="mx-auto mt-4 max-w-2xl text-lg text-slate-600">
            A complete workflow that helps surveyors generate reports
            quickly, accurately, and with minimal manual effort.
          </p>
        </div>

        {/* Feature Cards */}
        <div className="mt-16 grid gap-8 md:grid-cols-3">
          {features.map((feature) => {
            const Icon = feature.icon;

            return (
              <div
                key={feature.title}
                className="rounded-xl border border-slate-200 bg-slate-50 p-8 shadow-sm transition hover:-translate-y-1 hover:shadow-lg"
              >
                <div className="mb-6 flex h-14 w-14 items-center justify-center rounded-full bg-blue-100">
                  <Icon className="h-7 w-7 text-blue-600" />
                </div>

                <h3 className="text-xl font-semibold text-slate-900">
                  {feature.title}
                </h3>

                <p className="mt-4 leading-7 text-slate-600">
                  {feature.description}
                </p>
              </div>
            );
          })}
        </div>

      </div>
    </section>
  );
}