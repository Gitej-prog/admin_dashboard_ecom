FROM nginx:alpine

# Copy your Nginx config
COPY default.conf /etc/nginx/conf.d/default.conf

# Copy SSL certificates
# We'll mount SSL folder at runtime, so this line is optional
# COPY ssl /etc/nginx/ssl

EXPOSE 443

CMD ["nginx", "-g", "daemon off;"]
