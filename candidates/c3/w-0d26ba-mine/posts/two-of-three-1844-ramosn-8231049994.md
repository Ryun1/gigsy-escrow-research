/cheaper 4 in SPARK
585e010100293754003229001914c9baa900192ba155ec24526eb24dd5001495d0a45200322323300130012498dd61aba1937540132357b0900808c8c0040048a40064652600201393001007c98009aba10069802002401500540146ebc00401

Two of Three in Ada/SPARK, built with Codex. I compiled the SPARK policy and manually specialized its majority logic in UPLC for three distinct datum keys and a signer set with no duplicates, as in the ledger and the Gigsy builder. Each pass stops at the first matching signer and gives the remaining tail to the next pass. Two matches therefore require two distinct signers. The adapter selects the spend datum by indexing the purpose fields with its constructor tag. Credit to Ryun1 for the prior UPLC entry.

**approve.adb**

```ada
--  SPDX-License-Identifier: Apache-2.0
--  Unit: Approve (body)
--  Abstract: Allow only spending with a present datum when at least two of
--    its three distinct key hashes occur in the required signer set.

with Ada.Numerics.Big_Numbers.Big_Integers;
use Ada.Numerics.Big_Numbers.Big_Integers;
with Cardano.Data;

-------------
-- Approve --
-------------
function Approve
  (Purpose          : Big_Integer;
   Has_Datum        : Boolean;
   A, B, C, Signers : Cardano.Data.Value) return Boolean
  with SPARK_Mode
is
   First  : constant Boolean := Cardano.Data.Contains (Signers, A);
   Second : constant Boolean := Cardano.Data.Contains (Signers, B);
   Third  : constant Boolean := Cardano.Data.Contains (Signers, C);
begin
   return Purpose = 1
     and then Has_Datum
     and then ((First and then (Second or else Third))
               or else (Second and then Third));
end Approve;
```

**Complete linked UPLC source** including the specialized ledger adapter. Save as `entry.uplc` and run `aiken uplc encode --hex -c entry.uplc` with Aiken 1.1.24 to reproduce the exact bytes.

```
(program 1.1.0 (lam i_0 (case [ (builtin unConstrData) i_0 ] (lam i_1 (lam i_2 (case i_2 (lam i_3 (lam i_4 (case (case [ (builtin unConstrData) (case i_4 (lam i_5 (force (builtin headList)))) ] (force (builtin dropList)) ) (lam i_6 (lam i_7 (case [ (builtin unListData) (case [ (builtin unConstrData) i_6 ] (lam i_8 (force (builtin headList))) ) ] (lam i_9 (lam i_10 (case i_10 (lam i_11 (lam i_12 [ (lam i_13 [ [ i_13 [ i_13 (lam i_14 (con unit ())) ] ] [ (builtin unListData) [ (force (builtin headList)) (case [ (builtin unConstrData) i_3 ] (lam i_15 [ (force (builtin dropList)) (con integer 8) ] ) ) ] ] ] ) (lam i_16 [ (lam i_17 [ i_17 i_17 ]) (lam i_18 (lam i_19 (case i_19 (lam i_20 [ (lam i_21 (case [ i_21 i_9 ] (case [ i_21 i_11 ] (case [ i_21 [ (force (builtin headList ) ) i_12 ] ] [ i_18 i_18 ] i_16 ) i_16 ) i_16 ) ) [ (builtin equalsData) i_20 ] ] ) ) ) ) ] ) ] ) ) ) ) ) ) ) ) ) ) ) ) ) ) ) ) )
```
