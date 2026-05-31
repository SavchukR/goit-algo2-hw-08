# Task 1

Без кешу : 16.570939540863037   с
LRU-кеш  : 6.141554832458496 с  (прискорення ×2.7)

# Task 2

Output:

```

=== Msg stream ===
Msg 1 | User 2 | OK
Msg 2 | User 3 | OK
Msg 3 | User 4 | OK
Msg 4 | User 5 | OK
Msg 5 | User 1 | OK
Msg 6 | User 2 | X (wait 7.3031837940216064s)
Msg 7 | User 3 | X (wait 7.197404384613037s)
Msg 8 | User 4 | X (wait 7.086234092712402s)
Msg 9 | User 5 | X (wait 7.417241096496582s)
Msg 10 | User 1 | X (wait 6.760207891464233s)

Waiting 4 seconds...
=== New messages ===
Msg 11 | User 2 | OK
Msg 12 | User 3 | X (wait 0.29901742935180664s)
Msg 13 | User 4 | X (wait 0.8307449817657471s)
Msg 14 | User 5 | X (wait 0.8839361667633057s)
Msg 15 | User 1 | X (wait 0.3065676689147949s)
Msg 16 | User 2 | X (wait 7.997138261795044s)
Msg 17 | User 3 | OK
Msg 18 | User 4 | OK
Msg 19 | User 5 | OK
Msg 20 | User 1 | OK
```