# Image to PDF Converter - 프로젝트 요구사항

## 프로젝트 개요
여러 이미지 파일을 최적화하여 하나의 PDF 파일로 변환하는 커맨드라인 도구

## 주요 기능

### 1. 이미지 처리
- **입력 형식**:
  - JPG, PNG, BMP, GIF 등 일반적인 이미지 포맷 지원
  - 여러 이미지 파일을 한 번에 선택 가능
  - 와일드카드 패턴 지원 (예: *.jpg)

- **이미지 최적화**:
  - 해상도 조정: 사용자가 지정한 DPI로 변환 (72, 96, 150, 200, 300 DPI)
  - 크기 축소: 파일 크기를 줄이기 위한 압축
  - 품질 조정: 압축 품질 설정 가능 (1-100%)

### 2. PDF 생성
- 선택한 모든 이미지를 하나의 PDF 파일로 통합
- 이미지는 파일명 순으로 자동 정렬
- 페이지 크기/방향 설정 (A4, Letter, 자동 맞춤 등)

### 3. CLI 인터페이스

#### 필수 CLI 요소
- **이미지 선택**:
  - 위치 인자로 이미지 파일 경로 지정
  - 와일드카드 지원 (예: *.jpg, photos/*.png)
  - 여러 파일을 공백으로 구분하여 지정

- **변환 옵션**:
  - `--dpi`: 해상도(DPI) 선택 (72, 96, 150, 200, 300)
  - `--quality`: 압축 품질 (1-100)
  - `--page-size`: 페이지 크기 선택 (A4, A4_LANDSCAPE, LETTER, LETTER_LANDSCAPE, AUTO)

- **출력 설정**:
  - `-o, --output`: 출력 PDF 파일 경로 (필수)

- **진행상황 표시**:
  - `-v, --verbose`: 상세 출력 모드
  - 기본 모드: 간단한 진행 메시지
  - Verbose 모드: 각 이미지 처리 정보 및 압축률 표시

#### CLI 프레임워크
- Python 표준 라이브러리 `argparse` 사용
- 크로스 플랫폼 지원 (Windows, Linux, macOS)

## 기술 요구사항

### 플랫폼
- **운영체제**: Windows, Linux, macOS
- **Python 버전**: 3.12

### 필요한 라이브러리
- **이미지 처리**: Pillow (PIL)
- **PDF 생성**: img2pdf (효율적인 이미지-PDF 변환)

## 성능 요구사항
- 메모리 효율적인 이미지 처리 (대용량 이미지 대응)
- 순차적 처리로 간결한 구조 유지
- 명확한 에러 메시지 및 종료 코드

## 사용자 경험 (UX)
- 직관적인 명령줄 인터페이스
- 명확한 에러 메시지 표시
- 도움말 메시지 제공 (`-h, --help`)
- 진행 상황 피드백

## 배포 방식
- Python 스크립트로 직접 실행
- 의존성: Pillow, img2pdf만 필요
- 간단한 설치: `pip install pillow img2pdf`

## 사용 예시

```bash
# 기본 사용법
python main.py image1.jpg image2.png -o output.pdf

# 와일드카드 사용
python main.py *.jpg -o photos.pdf

# 옵션 지정
python main.py *.png -o output.pdf --dpi 300 --quality 95 --page-size A4

# Verbose 모드
python main.py images/*.jpg -o album.pdf -v
```

## 향후 확장 가능성
- 이미지 회전 기능
- 워터마크 추가
- PDF 암호 설정
- OCR 기능 (텍스트 검색 가능한 PDF)
- 병렬 처리 (멀티프로세싱)
- 설정 파일 지원
