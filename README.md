# AssertTrace example

This tiny shop demonstrates how two passing tests can hide a missing price check. The example pull request changes which orders the shop returns, leaving the tests untouched.

Open **Actions**, select **Compare price checks**, and look at the summary. Both versions should pass pytest. The comparison should show two observed checks falling to one. This demo uses the informational policy, so the workflow stays green. The default policy would block the change.

[How AssertTrace works](https://github.com/bvk4329-sudo/AssertTrace)
