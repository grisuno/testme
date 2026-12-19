---- MODULE Delivery ----
EXTENDS Naturals, Sequences, FiniteSets

CONSTANTS Commands, Dedupe, MaxQueued

VARIABLES queue, executed

vars == <<queue, executed>>

Init == queue = <<>> /\ executed = <<>>

Send(c) ==
    /\ Len(queue) < MaxQueued
    /\ queue' = Append(queue, c)
    /\ UNCHANGED executed

Deliver ==
    /\ Len(queue) > 0
    /\ \/ Dedupe /\ Head(queue) \notin {executed[i] : i \in 1..Len(executed)}
       \/ ~Dedupe
    /\ executed' = Append(executed, Head(queue))
    /\ queue' = Tail(queue)

Ack ==
    /\ Len(queue) > 0
    /\ queue' = Tail(queue)
    /\ UNCHANGED executed

Next == \E c \in Commands : Send(c) \/ Deliver \/ Ack

Spec == Init /\ [][Next]_vars /\ WF_vars(Next)

NoDoubleExecution ==
    \A i, j \in 1..Len(executed) : i < j => executed[i] # executed[j]

====
