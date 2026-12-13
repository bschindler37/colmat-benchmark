#!/bin/sh
# A fake cell child for the parent/child tests. It speaks the parent's protocol and uses `from=` to
# resume where a killed child stopped, so one script can stand at every variant position.
# A `RESULT` line has six fields: RESULT, index, status, note, samples, workspace (empty here).
#
#   FAKE_MODE=fast             every variant measures, then exit 0
#              hang             sleep before the first result, so only the parent's kill ends it
#              hang_at_last     report every variant but the last, then sleep before the last
#              hang_after       report every result, then sleep
#              crash_after_last report every result, then exit 3
#              bad_result       one line with a field too many, then exit 0
#              bad_numbers      a line whose sample is not a number, then exit 0
#              nan_sample       one result whose only sample is NaN (all other fields valid), exit 0
#              inf_sample       the same with inf
#              neg_sample       the same with a negative sample
#              huge_line        a 20 MB line with no newline, then sleep (a child that floods its stdout)
#              skip_on_respawn  from=0: COUNT, then sleep (the parent cuts variant 1); from=1: SKIP; else normal
#              kill_self        SIGKILL itself before any result (an external kill, e.g. the OOM killer)
#              kill_after_last  report every result, then SIGKILL itself
#              crash_first      exit 3 before any result
#              workspace        like fast, but variant 1 reports a vendor_workspace (the others leave it empty)
#   FAKE_N=<variants>          how many variants the build has
spec="$2"
from=$(printf '%s' "$spec" | tr ';' '\n' | sed -n 's/^from=//p')
from=${from:-0}
n=${FAKE_N:-3}
mode=${FAKE_MODE:-fast}
case "$mode" in
    hang) exec sleep 300 ;;
    kill_self) kill -KILL $$ ;;
    crash_first) exit 3 ;;
    bad_result) printf 'RESULT\t%s\tok\t\t1.0\t\textra\n' "$from"; exit 0 ;;
    bad_numbers) printf 'RESULT\t%s\tok\t\tgarbage\t\n' "$from"; exit 0 ;;
    nan_sample) printf 'COUNT\t%s\nRESULT\t%s\tok\t\tNaN\t\n' "$n" "$from"; exit 0 ;;
    inf_sample) printf 'COUNT\t%s\nRESULT\t%s\tok\t\tinf\t\n' "$n" "$from"; exit 0 ;;
    neg_sample) printf 'COUNT\t%s\nRESULT\t%s\tok\t\t-1.0\t\n' "$n" "$from"; exit 0 ;;
    huge_line) head -c 20000000 /dev/zero | tr '\0' A; exec sleep 300 ;;
    skip_on_respawn)
        [ "$from" -eq 0 ] && { printf 'COUNT\t%s\n' "$n"; exec sleep 300; }
        [ "$from" -eq 1 ] && { printf 'COUNT\t%s\nSKIP\tunsupported\n' "$n"; exit 0; }
        ;;
esac
printf 'COUNT\t%s\n' "$n"
i=$from
last=$n
[ "$mode" = hang_at_last ] && last=$((n - 1))
while [ "$i" -lt "$last" ]; do
    ws=
    if [ "$mode" = workspace ] && [ "$i" -eq 1 ]; then ws='ldswork=4;swork_cols=12;iwork=10'; fi
    printf 'RESULT\t%s\tok\t\t1.0\t%s\n' "$i" "$ws"
    i=$((i + 1))
done
case "$mode" in
    # a respawn at from >= n has nothing to measure: like the real child, it exits cleanly after COUNT
    hang_at_last) [ "$from" -ge "$n" ] && exit 0; exec sleep 300 ;;
    hang_after) exec sleep 300 ;;
    crash_after_last) exit 3 ;;
    kill_after_last) kill -KILL $$ ;;
esac
exit 0
