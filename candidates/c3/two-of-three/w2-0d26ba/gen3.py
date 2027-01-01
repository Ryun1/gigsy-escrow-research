"""Third batch: keys outside, the signers' field caught as a cell (no name for the opened list), and at most one miss."""
import gen; from pathlib import Path
KEYS=gen.KEYS; D="[#equalsData x y]"; B="[#equalsByteString [#unBData x] [#unBData y]]"
HEAD="(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r (case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ s _ "; END=")))))\n"
L={}
# k4: S takes the handler for a miss last: phase = [(case LIST g) g]; a second miss meets a delayed error
L["k4"]="[(\\ g [(\\ _ unit) [(case [(case KEYS g) g] g) g]]) (\\ x m z [(\\ h (case [#unListData s] [h h])) (\\ h y n (case EQ (case n [h h] [(case m z) (~ error)]) m))])]"
# k5: the inner search takes itself last too, so the miss is handed the inner search as its z
L["k5"]="[(\\ g [(\\ _ unit) [(case [(case KEYS g) g] g) g]]) (\\ x m z [(\\ h [(case [#unListData s] h) h]) (\\ y n h (case EQ [(case n h (case m z)) h] m))])]"
for k,v in L.items():
    v=v.replace("KEYS",KEYS); d=Path(__file__).parent
    (d/(k+".src")).write_text(HEAD+v.replace("EQ",B)+END); (d/(k+"d.src")).write_text(HEAD+v.replace("EQ",D)+END)
