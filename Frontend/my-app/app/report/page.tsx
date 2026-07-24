"use client";

import React, { useState } from "react";

const API_URL = process.env.NEXT_PUBLIC_API_URL;

const ReportPage = () => {
    const [policyFile, setPolicyFile] =
        useState<File | null>(null);

    const [rcFile, setRcFile] =
        useState<File | null>(null);

    const [dlFile, setDlFile] =
        useState<File | null>(null);

    const [loading, setLoading] =
        useState(false);

    const [result, setResult] =
        useState<any>(null);

    const extractDocument = async (
        file: File,
        documentType: string
    ) => {

        const formData = new FormData();

        formData.append(
            "file",
            file
        );

        formData.append(
            "document_type",
            documentType
        );


        const response =
            await fetch(
                `${API_URL}/api/document/extract`,
                {
                    method: "POST",
                    body: formData
                }
            );

        if (!response.ok) {
            throw new Error(
                `${documentType} extraction failed`
            );
        }

        return response.json();
    };

    const handleGenerate =
        async () => {

            if (
                !policyFile &&
                !rcFile &&
                !dlFile
            ) {
                alert(
                    "Please upload at least one file."
                );

                return;
            }

            try {

                setLoading(true);

                const extractionPromises =
                    [];

                const documentOrder:string[] = [];

                if (policyFile) {

                    extractionPromises.push(
                        extractDocument(
                            policyFile,
                            "policy"
                        )
                    );

                    documentOrder.push(
                        "policy"
                    );
                }

                if (rcFile) {

                    extractionPromises.push(
                        extractDocument(
                            rcFile,
                            "rc"
                        )
                    );

                    documentOrder.push(
                        "rc"
                    );
                }

                if (dlFile) {

                    extractionPromises.push(
                        extractDocument(
                            dlFile,
                            "driving_license"
                        )
                    );

                    documentOrder.push(
                        "driving_license"
                    );
                }

                const extracted =
                    await Promise.all(
                        extractionPromises
                    );

                const results: any =
                    {};

                extracted.forEach(
                    (
                        item,
                        index
                    ) => {

                        results[
                            documentOrder[
                            index
                            ]
                        ] = item;
                    }
                );

                /*
                    Merge call
                */

                const mergeResponse =
                    await fetch(
                        `${API_URL}/api/report/merge`,
                        {
                            method: "POST",
                            headers: {
                                "Content-Type":
                                    "application/json"
                            },
                            body:
                                JSON.stringify(
                                    {
                                        policy_data:
                                            results
                                                .policy
                                                ?.data ??
                                            null,

                                        rc_data:
                                            results
                                                .rc
                                                ?.data ??
                                            null,

                                        dl_data:
                                            results
                                                .driving_license
                                                ?.data ??
                                            null
                                    }
                                )
                        }
                    );

                if (
                    mergeResponse.ok
                ) {

                    results.merged =
                        await mergeResponse.json();
                }

                setResult(
                    results
                );

            } catch (error) {

                console.error(
                    error
                );

                alert(
                    "Something went wrong."
                );

            } finally {

                setLoading(false);
            }
        };

    const handleDownload =
        async () => {

            const formData =
                new FormData();

            if (policyFile) {
                formData.append(
                    "policy_file",
                    policyFile
                );
            }

            if (rcFile) {
                formData.append(
                    "rc_file",
                    rcFile
                );
            }

            if (dlFile) {
                formData.append(
                    "dl_file",
                    dlFile
                );
            }

            const response =
                await fetch(
                    `${API_URL}/api/report/generate`,
                    {
                        method: "POST",
                        body: formData
                    }
                );

            const blob =
                await response.blob();

            const url =
                window.URL
                    .createObjectURL(
                        blob
                    );

            const a =
                document.createElement(
                    "a"
                );

            a.href = url;

            a.download =
                "Survey_Report.docx";

            a.click();
        };

    return (
        <div className="max-w-3xl mx-auto p-8 space-y-6">

            <h1 className="text-3xl font-bold">
                Generate Report
            </h1>

            <div className="space-y-4">

                <div>
                    <p className="font-semibold">
                        Insurance Policy
                    </p>

                    <input
                        type="file"
                        accept=".pdf,.png,.jpg,.jpeg"
                        onChange={(e) =>
                            setPolicyFile(
                                e.target
                                    .files?.[0] ??
                                null
                            )
                        }
                    />

                    {
                        policyFile &&
                        (
                            <p className="text-sm text-gray-500">
                                {
                                    policyFile.name
                                }
                            </p>
                        )
                    }
                </div>

                <div>
                    <p className="font-semibold">
                        Registration Certificate
                    </p>

                    <input
                        type="file"
                        accept=".pdf,.png,.jpg,.jpeg"
                        onChange={(e) =>
                            setRcFile(
                                e.target
                                    .files?.[0] ??
                                null
                            )
                        }
                    />

                    {
                        rcFile &&
                        (
                            <p className="text-sm text-gray-500">
                                {
                                    rcFile.name
                                }
                            </p>
                        )
                    }
                </div>

                <div>
                    <p className="font-semibold">
                        Driving License
                    </p>

                    <input
                        type="file"
                        accept=".pdf,.png,.jpg,.jpeg"
                        onChange={(e) =>
                            setDlFile(
                                e.target
                                    .files?.[0] ??
                                null
                            )
                        }
                    />

                    {
                        dlFile &&
                        (
                            <p className="text-sm text-gray-500">
                                {
                                    dlFile.name
                                }
                            </p>
                        )
                    }
                </div>

            </div>

            <button
                onClick={
                    handleGenerate
                }
                disabled={
                    loading
                }
                className="
                    bg-blue-600
                    text-white
                    px-6
                    py-3
                    rounded-lg
                    disabled:opacity-50
                "
            >
                {
                    loading
                        ? "Generating..."
                        : "Generate Report"
                }
            </button>

            {
                result &&
                (
                    <pre
                        className="
                            bg-black
                            text-green-400
                            p-6
                            rounded-lg
                            overflow-auto
                            text-sm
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

            <button
                onClick={
                    handleDownload
                }
            >
                Download Report
            </button>

        </div>
    );
};

export default ReportPage;