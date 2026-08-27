# FastAPI RBAC Demo

FastAPIでRole-Based Access Control（RBAC）を実装するデモです。

## 概要

認証済みユーザーにRoleを割り当て、Roleごとにアクセス可能なAPIを制御します。

このデモでは以下の3つのRoleを使用します。

```text
user
editor
admin
```

## 使用技術

- Python
- FastAPI
- Uvicorn
- HTTP Bearer Authentication
- FastAPI Dependencies

## AuthenticationとAuthorization

Authenticationは「誰なのか」を確認します。

```text
Token
 ↓
get_current_user()
 ↓
User identified
```

Authorizationは「何をする権限があるか」を確認します。

```text
User
 ↓
Role
 ↓
Permission Check
```

## Role

```text
user
  ↓
一般ユーザー

editor
  ↓
編集権限あり

admin
  ↓
管理権限あり
```

## API

### GET `/profile`

認証済みユーザーなら利用できます。

```text
user   → 200
editor → 200
admin  → 200
```

### GET `/editor`

editorまたはadminのみ利用できます。

```text
user   → 403 Forbidden
editor → 200
admin  → 200
```

### GET `/admin`

adminのみ利用できます。

```text
user   → 403 Forbidden
editor → 403 Forbidden
admin  → 200
```

## Test Tokens

学習用として以下の固定Tokenを使用します。

```text
alice-token
→ role: user

editor-token
→ role: editor

admin-token
→ role: admin
```

Swagger UIの `Authorize` からTokenを入力できます。

HTTP Headerでは以下の形式になります。

```text
Authorization: Bearer alice-token
```

## Dependency

認証には以下の依存関数を使用します。

```text
get_current_user()
```

admin専用APIでは、

```text
require_admin()
```

editorまたはadmin用APIでは、

```text
require_editor_or_admin()
```

を使用します。

```text
Request
  ↓
HTTPBearer
  ↓
get_current_user
  ↓
Role Check
  ↓
Endpoint
```

## 401と403

```text
401 Unauthorized
→ 認証できていない
→ Tokenがない / 無効

403 Forbidden
→ 誰なのかは分かっている
→ しかし必要な権限がない
```

## セットアップ

```bash
python -m venv .venv
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## 学習ポイント

- RBAC
- Authentication
- Authorization
- Role
- Permission
- HTTPBearer
- FastAPI Depends
- HTTP 401 Unauthorized
- HTTP 403 Forbidden
- RoleごとのAPIアクセス制御