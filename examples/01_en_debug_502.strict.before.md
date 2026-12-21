Great question! The reason you're seeing 502 Bad Gateway errors is likely that your nginx reverse proxy is forwarding requests to the wrong upstream port. Let me walk you through what's happening and how to fix it.

When nginx receives a request, it forwards it to the upstream server defined in your configuration. If nothing is listening on that port, nginx returns a 502 Bad Gateway error to the client. This is actually a very common issue when the backend application is started on a different port than the one configured in nginx. It's worth noting that the error message in the browser does not tell you which port nginx is targeting, so you have to check the configuration yourself.

Here's how to check and fix it step by step:

1. Open your nginx configuration file, usually located at `/etc/nginx/nginx.conf` or `/etc/nginx/sites-available/default`.
2. Look for the `upstream` block and find the `server` line.
3. Compare the port there with the port your application is actually listening on.
4. Update the port in the upstream block to match.
5. Reload nginx with `sudo nginx -s reload` and test again.

Here is the full configuration file with the fix applied:

```nginx
upstream app {
    server 127.0.0.1:8080;
}

server {
    listen 80;
    server_name example.com;

    location / {
        proxy_pass http://app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

In your case, nginx was pointing at `127.0.0.1:3000` on line 12 of `nginx.conf` while your Node app listens on `8080`. After the change, `curl -I http://localhost` should return `200`.

Hope this helps! Feel free to ask if you have any other questions.
