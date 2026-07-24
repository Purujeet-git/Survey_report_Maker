import Link from "next/link";

export default function CTA() {
  return (
    <section className="bg-blue-600 py-20">
      <div className="mx-auto max-w-4xl px-6 text-center">

        <h2 className="text-4xl font-bold text-white">
          Ready to Generate Your Survey Report?
        </h2>

        <p className="mt-6 text-lg text-blue-100">
          Upload your vehicle documents and let our AI generate a
          professional survey report within minutes.
        </p>

        <Link
          href="/generate-report"
          className="mt-10 inline-block rounded-lg bg-white px-8 py-4 text-lg font-semibold text-blue-600 transition hover:bg-slate-100"
        >
          Generate Report
        </Link>

      </div>
    </section>
  );
}