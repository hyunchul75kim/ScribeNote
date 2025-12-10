# ScribeNote - PDF 텍스트 추출 프로그램

`repository/pdfs` 폴더에 있는 모든 PDF 파일에서 텍스트를 자동으로 추출하는 Python 프로그램입니다.

## 기능

- 📄 PDF 파일 자동 감지 및 일괄 처리
- 📑 페이지별 텍스트 추출
- 💾 UTF-8 인코딩으로 텍스트 파일 저장
- 📁 필요한 폴더 자동 생성
- 📊 처리 진행 상황 실시간 출력

## 설치

### 필수 요구사항
- Python 3.x

### 패키지 설치
```bash
pip install -r requirements.txt
```

## 사용 방법

1. **PDF 파일 준비**
   - `repository/pdfs` 폴더에 추출할 PDF 파일들을 넣습니다.

2. **프로그램 실행**
   ```bash
   python extract_pdf_text.py
   ```

3. **결과 확인**
   - 추출된 텍스트는 `repository/extracted_texts` 폴더에 저장됩니다.
   - 각 PDF 파일명과 동일한 이름의 `.txt` 파일로 생성됩니다.

## 프로젝트 구조

```
ScribeNote/
├── extract_pdf_text.py          # 메인 프로그램
├── requirements.txt              # 패키지 의존성
├── repository/
│   ├── pdfs/                     # 입력: PDF 파일 위치
│   └── extracted_texts/          # 출력: 추출된 텍스트 저장
└── README.md                     # 본 문서
```

## 출력 형식

각 PDF 파일에 대해 다음과 같은 형식으로 텍스트가 추출됩니다:

```
원본 파일: example.pdf
==================================================

=== 페이지 1 ===
[페이지 1의 텍스트 내용]

=== 페이지 2 ===
[페이지 2의 텍스트 내용]
...
```

## 주요 특징

- ✅ 대소문자 구분 없이 `.pdf`, `.PDF` 모두 인식
- ✅ 폴더가 없으면 자동 생성
- ✅ 한글을 포함한 모든 문자 지원 (UTF-8)
- ✅ 에러 발생 시 적절한 메시지 출력

## 의존성

- `pdfplumber>=0.10.0` - PDF 텍스트 추출 라이브러리

## 라이선스

이 프로젝트는 개인 사용 목적으로 개발되었습니다.

