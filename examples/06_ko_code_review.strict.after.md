`useUser.ts:14` — `useEffect` 의존성 배열이 비어 있어 `userId` 변경 시 재요청 안 됨. `userId` 추가 + 언마운트 시 상태 업데이트 방지용 `AbortController`:

```diff
-useEffect(() => {
-  fetch(`/api/users/${userId}`).then((res) => res.json()).then(setUser);
-}, []);
+useEffect(() => {
+  const controller = new AbortController();
+  fetch(`/api/users/${userId}`, { signal: controller.signal })
+    .then((res) => res.json())
+    .then(setUser)
+    .catch((err) => {
+      if (err.name !== 'AbortError') setError(err);
+    });
+  return () => controller.abort();
+}, [userId]);
```

- 네트워크 실패 시 사용자 피드백 없음 → `setError` UI 추가 필요
