nginx proxies to `localhost:3000`, but the app listens on `8080`. Fix `upstream app` in `nginx.conf:12`:

```diff
-    server 127.0.0.1:3000;
+    server 127.0.0.1:8080;
```

Verify: `sudo nginx -s reload && curl -I http://localhost` → `200`
