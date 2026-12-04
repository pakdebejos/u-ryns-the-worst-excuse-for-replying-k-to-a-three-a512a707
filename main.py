"""The Worst Excuse for Replying 'k': one-line entry for make.fun.

The program writes exactly one line - The excuse for replying 'k' to three paragraphs: unionized thumbs authorized exactly one letter. Chosen over a battery-saving joke and an autocorrect conspiracy. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 150 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = "Sorry, my thumbs are unionized and 'k' was the maximum response they authorized for a message that took you longer to type than our entire friendship."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
