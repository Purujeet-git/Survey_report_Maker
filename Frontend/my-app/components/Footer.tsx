import Link from "next/link";
import { FileText, Mail, Phone } from "lucide-react";

export default function Footer() {
  return (
    <footer className="bg-slate-900 text-white">
      <div className="mx-auto grid max-w-7xl gap-12 px-6 py-14 md:grid-cols-3">

        {/* Brand */}
        <div>
          <div className="flex items-center gap-2">
            <FileText className="h-7 w-7 text-blue-400" />

            <h3 className="text-2xl font-bold">
              Survey Report Maker
            </h3>
          </div>

          <p className="mt-4 text-slate-400 leading-7">
            AI-powered vehicle survey report generation that helps
            surveyors save time, reduce manual effort, and improve
            accuracy.
          </p>
        </div>

        {/* Quick Links */}
        <div>
          <h4 className="text-lg font-semibold">
            Quick Links
          </h4>

          <ul className="mt-5 space-y-3 text-slate-400">
            <li>
              <Link href="/" className="hover:text-white">
                Home
              </Link>
            </li>

            <li>
              <Link
                href="/generate-report"
                className="hover:text-white"
              >
                Generate Report
              </Link>
            </li>

            <li>
              <Link
                href="/billing"
                className="hover:text-white"
              >
                Billing
              </Link>
            </li>

            <li>
              <Link
                href="/about"
                className="hover:text-white"
              >
                About
              </Link>
            </li>

            <li>
              <Link
                href="/contact"
                className="hover:text-white"
              >
                Contact
              </Link>
            </li>
          </ul>
        </div>

        {/* Contact */}
        <div>
          <h4 className="text-lg font-semibold">
            Contact
          </h4>

          <div className="mt-5 space-y-4 text-slate-400">

            <div className="flex items-center gap-3">
              <Mail className="h-5 w-5 text-blue-400" />
              <span>support@example.com</span>
            </div>

            <div className="flex items-center gap-3">
              <Phone className="h-5 w-5 text-blue-400" />
              <span>+91 XXXXX XXXXX</span>
            </div>

          </div>
        </div>

      </div>

      <div className="border-t border-slate-800 py-6 text-center text-sm text-slate-500">
        © {new Date().getFullYear()} Survey Report Maker. All Rights Reserved.
      </div>
    </footer>
  );
}