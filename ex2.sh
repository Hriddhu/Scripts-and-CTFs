#!/bin/bash

read -p "Say smth" var
matches=$(grep -i "$var" /etc/passwd 2>/dev/null)
if [ -z "$var" ]; then
  echo "Cmon bruh say smth"
fi
if [ $var -gt 1 ] && [ $var -lt 1000 ] 2>/dev/null ; then
  echo "I knew, Between 1 and 1000"   

elif [ $var=="malware" || $var=="reverse" ]; then
  echo "Memory Out of Bound Error"
else
  echo "No REA repo applied: "$matches"" 
fi 
