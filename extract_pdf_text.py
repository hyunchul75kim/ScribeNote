"""
PDF 텍스트 추출 프로그램
repository/pdfs 폴더에 있는 모든 PDF 파일에서 텍스트를 추출합니다.
"""

import os
import sys
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    print("pdfplumber가 설치되어 있지 않습니다.")
    print("다음 명령어로 설치해주세요: pip install pdfplumber")
    sys.exit(1)


def extract_text_from_pdf(pdf_path):
    """
    PDF 파일에서 텍스트를 추출합니다.
    
    Args:
        pdf_path: PDF 파일 경로
        
    Returns:
        추출된 텍스트 문자열
    """
    text_content = []
    
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, start=1):
                text = page.extract_text()
                if text:
                    text_content.append(f"=== 페이지 {page_num} ===\n{text}\n")
        
        return "\n".join(text_content)
    
    except Exception as e:
        return f"오류 발생: {str(e)}"


def process_pdf_folder(folder_path):
    """
    폴더 내의 모든 PDF 파일을 처리합니다.
    
    Args:
        folder_path: PDF 파일이 있는 폴더 경로
    """
    folder = Path(folder_path)
    
    # 폴더가 존재하는지 확인
    if not folder.exists():
        print(f"경고: 폴더가 존재하지 않습니다: {folder_path}")
        print(f"폴더를 생성합니다...")
        folder.mkdir(parents=True, exist_ok=True)
        print(f"폴더가 생성되었습니다. PDF 파일을 추가한 후 다시 실행해주세요.")
        return
    
    # PDF 파일 찾기
    pdf_files = list(folder.glob("*.pdf")) + list(folder.glob("*.PDF"))
    
    if not pdf_files:
        print(f"PDF 파일을 찾을 수 없습니다: {folder_path}")
        return
    
    print(f"총 {len(pdf_files)}개의 PDF 파일을 찾았습니다.\n")
    
    # 출력 폴더 생성
    output_folder = folder.parent / "extracted_texts"
    output_folder.mkdir(parents=True, exist_ok=True)
    
    # 각 PDF 파일 처리
    for pdf_file in pdf_files:
        print(f"처리 중: {pdf_file.name}")
        
        # 텍스트 추출
        extracted_text = extract_text_from_pdf(pdf_file)
        
        # 텍스트 파일로 저장
        output_file = output_folder / f"{pdf_file.stem}.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"원본 파일: {pdf_file.name}\n")
            f.write(f"{'='*50}\n\n")
            f.write(extracted_text)
        
        print(f"  → 저장 완료: {output_file}")
        print(f"  → 추출된 텍스트 길이: {len(extracted_text)} 문자\n")
    
    print(f"\n모든 작업이 완료되었습니다!")
    print(f"추출된 텍스트는 다음 폴더에 저장되었습니다: {output_folder}")


def main():
    """메인 함수"""
    # 스크립트가 있는 디렉토리를 기준으로 경로 설정
    script_dir = Path(__file__).parent
    pdf_folder = script_dir / "repository" / "pdfs"
    
    print("=" * 60)
    print("PDF 텍스트 추출 프로그램")
    print("=" * 60)
    print(f"대상 폴더: {pdf_folder}\n")
    
    process_pdf_folder(pdf_folder)


if __name__ == "__main__":
    main()
