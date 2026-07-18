from pathlib import Path
from uuid import uuid4

from docx import Document


TEMPLATE_PATH = Path(
    "templates/survey_report_template.docx"
)

print(TEMPLATE_PATH)



REPORT_DIR = Path(
    "generated_reports"
)

REPORT_DIR.mkdir(
    exist_ok=True
)


def replace_text(
    document:Document,
    replacements:dict
):
    
    print(replacements)

    for paragraph in (
        document.paragraphs
    ):
        
        # print("PARA:",repr(paragraph.text))

        for key, value in (
            replacements.items()
        ):
            # print(key,value)

            placeholder = (
                "{{"
                + key
                + "}}"
            )

            if (
                placeholder
                in paragraph.text
            ):
                # print(paragraph.text)
                paragraph.text = (
                    paragraph.text
                    .replace(
                        placeholder,
                        str(
                            value
                            or ""
                        )
                    )
                )

    for table in (
        document.tables
    ):

        for row in (
            table.rows
        ):

            for cell in (
                row.cells
            ):
                # print(
                #     "CELL:",
                #     repr(cell.text)
                # )

                for key, value in (
                    replacements.items()
                ):

                    placeholder = (
                        "{{"
                        + key
                        + "}}"
                    )

                    if (
                        placeholder
                        in cell.text
                    ):

                        cell.text = (
                            cell.text
                            .replace(
                                placeholder,
                                str(
                                    value
                                    or ""
                                )
                            )
                        )



def generate_docx_report(
    merged_data: dict
):
    
    print("REPORT DATA")
    print(merged_data)

    document = Document(
        TEMPLATE_PATH
    )

    replace_text(
        document,
        merged_data
    )

    filename = (
        f"{uuid4().hex}.docx"
    )

    output_path = (
        REPORT_DIR /
        filename
    )

    document.save(
        output_path
    )
    
    print(output_path)

    return output_path