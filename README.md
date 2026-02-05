# Python FastAPI Demo - Product Management API

간단한 상품 관리 REST API 데모 애플리케이션입니다.

## 기능

- ✅ 상품 목록 조회
- ✅ 상품 상세 조회
- ✅ 상품 생성
- ✅ 상품 수정
- ✅ 상품 삭제
- ✅ 통계 조회
- ✅ Health Check

## 로컬 실행 방법

### 1. 가상환경 생성 및 활성화

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 애플리케이션 실행

```bash
python main.py
```

또는

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. 브라우저에서 확인

- 🎨 **Web UI**: http://localhost:8080
- 📚 API 문서: http://localhost:8080/docs
- ❤️ Health Check: http://localhost:8080/health
- 🛍️ 상품 API: http://localhost:8080/api/products

## API 엔드포인트

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API 정보 |
| GET | `/health` | Health check |
| GET | `/api/products` | 모든 상품 조회 |
| GET | `/api/products/{id}` | 특정 상품 조회 |
| POST | `/api/products` | 새 상품 생성 |
| PUT | `/api/products/{id}` | 상품 수정 |
| DELETE | `/api/products/{id}` | 상품 삭제 |
| GET | `/api/stats` | 통계 조회 |

## Containerization Solution으로 Dockerfile 생성하기

1. 언어 선택: **Python**
2. 설정 입력:
   - Base Image: `python:3.11-slim`
   - 포트: `8080`
   - 서비스 URL: `/health`
   - 실행 명령어: `uvicorn main:app --host 0.0.0.0 --port 8080`
3. Dockerfile 생성 및 다운로드
4. (선택) Jenkins 빌드 설정

## 테스트 명령어

```bash
# Health Check
curl http://localhost:8080/health

# 상품 목록 조회
curl http://localhost:8080/api/products

# 통계 조회
curl http://localhost:8080/api/stats

# 새 상품 생성
curl -X POST http://localhost:8080/api/products \
  -H "Content-Type: application/json" \
  -d '{"name":"Keyboard","description":"Mechanical keyboard","price":89.99,"stock":75}'
```

## Web UI 기능

브라우저에서 http://localhost:8080 접속 시:

- ✅ 실시간 통계 대시보드 (총 상품 수, 총 가치, 평균 가격, 총 재고)
- ✅ 상품 목록 조회
- ✅ 새 상품 추가 폼
- ✅ 상품 삭제 기능
- ✅ API 엔드포인트 링크
