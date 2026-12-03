#!/bin/bas#!/bin/bash

var="8dm7KsjU28B7v621Jls"
value="ERmFRMVZ0U2paTlJYTkxDZz09Cg"

for i in {1..40}; do
    var=$(echo "$var" | base64)
    len=$(echo "$var" | wc -c)

    if [ "$len" -gt 113450 ] && [[ "$var" == *"$value"* ]]; then
        echo "Matched at i=$i, len=$len"
        echo "Last 20 chars of var:"
        printf '%s' "$var" | tail -c 20 | tr -d '\n' 
        #echo ""
        break
    fi
done
