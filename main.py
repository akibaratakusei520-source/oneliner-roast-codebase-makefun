"""Entry for make.fun's "One Line, No Mercy: Roast Your Codebase".

The program writes ONE line (at most 180 characters) to
/output/entry.txt: a single-sentence roast of a messy codebase.
The angle is the archaeological dig: TODOs from 2019, three date
libraries doing the same job, and one function whose name is a
cry for help that nobody dares to delete — topped with the
punchline that the code now reviews itself out of fear. The line
is assembled from three fragments so the joints stay invisible:
what lands in entry.txt is one unbroken sentence of 169 chars.
"""
import os

LINE = (
    "Our codebase has 14 TODOs from 2019, three date libraries, and a "
    "function called doStuff_final_v2_REAL that nobody dares to delete "
    "— the code reviews itself out of fear."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
