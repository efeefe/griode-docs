#!/usr/bin/env python3
"""
Build all 10 Griode PDFs (English + Brazilian Portuguese):
  Complete User Manual + Quick Reference Poster (EN + PT-BR)
  Kids & Beginners Guide + Kids Poster (EN + PT-BR)
  Music Theory Quest for 10-Year-Olds (EN + PT-BR)

Requires: pandoc, chromium
"""

import build_pdfs
import build_pdfs_kids_en
import build_pdfs_kids_ptbr
import build_pdfs_ptbr
import build_pdfs_theory_kids


def main():
    print("=== 1/5: English Complete User Manual & Poster ===")
    build_pdfs.main()
    print("=== 2/5: PT-BR Complete User Manual & Poster ===")
    build_pdfs_ptbr.main()
    print("=== 3/5: English Kids Guide & Poster ===")
    build_pdfs_kids_en.main()
    print("=== 4/5: PT-BR Kids Guide & Poster ===")
    build_pdfs_kids_ptbr.main()
    print("=== 5/5: Kids Music Theory Quest (EN + PT-BR) ===")
    build_pdfs_theory_kids.main()
    print("All 10 PDFs built successfully!")


if __name__ == "__main__":
    main()
