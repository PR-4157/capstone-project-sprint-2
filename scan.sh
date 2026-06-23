#!/bin/bash

IMAGE=$1
SEVERITY=${SEVERITY:-HIGH,CRITICAL}

trivy image \
  --severity $SEVERITY \
  --exit-code 1 \
  $IMAGE
