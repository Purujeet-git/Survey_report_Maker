import Link from "next/link";

export default function Hero() {
  return (
    <section className="bg-slate-50">
      <div className="mx-auto flex max-w-7xl flex-col items-center px-6 py-24 text-center">

        {/* Badge */}
        <span className="rounded-full bg-blue-100 px-4 py-2 text-sm font-medium text-blue-700">
          AI Powered Vehicle Survey Reports
        </span>

        {/* Heading */}
        <h1 className="mt-6 max-w-4xl text-5xl font-bold leading-tight text-slate-900 md:text-6xl">
          Generate Professional Survey Reports in Minutes
        </h1>

        {/* Description */}
        <p className="mt-6 max-w-2xl text-lg leading-8 text-slate-600">
          Upload your Insurance Policy, Registration Certificate and
          Driving License. Our AI automatically extracts, validates,
          and merges the information into a ready-to-use survey report.
        </p>

        {/* Buttons */}
        <div className="mt-10 flex flex-col gap-4 sm:flex-row">

          <Link
            href="/generate-report"
            className="rounded-lg bg-blue-600 px-8 py-3 font-semibold text-white transition hover:bg-blue-700"
          >
            Generate Report
          </Link>

          <Link
            href="/about"
            className="rounded-lg border border-slate-300 px-8 py-3 font-semibold text-slate-700 transition hover:bg-slate-100"
          >
            Learn More
          </Link>

        </div>

      </div>
    </section>
  );
}