# TLA+ skill examples

`Delivery.tla` models a retained command queue with an ack. Run it from
this directory:

    npx -y tla -config Delivery.cfg MC.tla          # No error: dedupe holds
    npx -y tla -config DeliveryNoDedupe.cfg MC.tla  # NoDoubleExecution violated

The second run is the point: a checker that never fails proves nothing.
With the JVM toolchain use `java -cp tla2tools.jar tlc2.TLC -config Delivery.cfg MC.tla`.
