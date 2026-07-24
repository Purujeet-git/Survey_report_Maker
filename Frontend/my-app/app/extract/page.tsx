'use client'
import React from 'react'
import { useState } from 'react'

const page = () => {
    const [file, setFile] =
        useState<File | null>(null);

    const [documentType, setDocumentType] =
        useState("policy");

    const [loading, setLoading] =
        useState(false);

    const [result, setResult] =
        useState<any>(null);

    const handleExtract =
        async () => {

            if (!file)
                return;

            try {

                setLoading(true);

                const formData =
                    new FormData();

                formData.append(
                    "file",
                    file
                );

                formData.append(
                    "document_type",
                    documentType
                );

                const API_URL = process.env.NEXT_PUBLIC_API_URL;

                const response =
                    await fetch(
                        `${API_URL}/api/document/extract`,
                        {
                            method: "POST",
                            body: formData,
                        }
                    );

                const data =
                    await response.json();

                setResult(data);

            } finally {

                setLoading(false);
            }
        };


    return (
        <div>

            <select
                value={documentType}
                onChange={(e) =>
                    setDocumentType(
                        e.target.value
                    )
                }
                className="
        border
        rounded-lg
        p-3
        w-full
    "
            >
                <option value="policy">
                    Insurance Policy
                </option>

                <option value="rc">
                    Registration Certificate
                </option>

                <option value="driving_license">
                    Driving License
                </option>
            </select>

            <input
                type="file"
                onChange={(e) => {

                    const selected =
                        e.target.files?.[0];

                    if (selected)
                        setFile(selected);
                }}
            />

            <button
                onClick={handleExtract}
                disabled={loading}
            >
                {
                    loading
                        ? "Extracting..."
                        : "Extract"
                }
            </button>

            {
                result && (

                    <pre
                        className="
                bg-black
                text-green-400
                p-4
                rounded-lg
                overflow-auto
            "
                    >
                        {
                            JSON.stringify(
                                result,
                                null,
                                2
                            )
                        }
                    </pre>
                )
            }
        </div>
    )
}

export default page