# install awscli
```
brew install awscli
```

# set the environment variables
```
export AWS_ACCESS_KEY_ID=admin
export AWS_SECRET_ACCESS_KEY=password123
export AWS_DEFAULT_REGION=us-east-1
```

# add bucket
```
aws --endpoint-url http://localhost:8333 s3 mb s3://warehouse
```

# list buckets
```
aws --endpoint-url http://localhost:8333 s3 ls
```
