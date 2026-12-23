#!/bin/bash
# helper: copy a saved soqlQuery result into the cache under the name the script asked for, then ask for the next query
# usage: tam_snapshot/next.sh <cacheDir> <prevAccounts> <outDir> [<resultFile> <cacheName>]
C=$1; P=$2; O=$3
if [ -n "$4" ]; then cp "$4" "$C/$5"; fi
node "$(dirname "$0")/build.js" "$C" "$P" "$O"
