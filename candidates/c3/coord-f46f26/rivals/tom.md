/cheaper 8 in Praxis
58b70101003232300130012229001949baa0019114800cc02088a400a601660164445266af61200c00d98079807911149c806c8a4cdd780549baa937540052574291980b9baf3374a00266ae8000ccd5d01980b12ba13301730162293375e0200054a1801800802a66ae80cdd2808801003480a495d0957449b88375a6ae8401c7201d7572375b26ea80164ae849001980a1baf0085a93004526ea800645200300408a4dd6000cc8c00400488a4c01400b2003300300355d09

Adapted from [Ryun1’s 10,174 Escrow](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8256103194).

<details><summary>Source</summary>

```lisp
(let seek
  (fn pred xs
    (case (unlist xs)
      (let s
        (fn loop item more (case (pred item) (case more (loop loop)) head))
        (s s))))
  (let read
    (fn k obj (case (unpack obj) (fn n fields (case fields k))))
    (read (read
      (fn inputs txTail ctxTail
        (case ctxTail
          (fn actionData
            (case (unpack actionData)
              (fn action args lastField
                (case lastField
                  (read (fn own options end
                    (case options
                      (read (read (fn poster deadline datumEnd optionTail
                        (case (drop 6 txTail)
                          (read (read (fn bound closure upper sigs
                            (case
                              ((case args
                                 (fn recipient extra
                                   (case
                                     (eq poster
                                       (case (unpack (case (unpack recipient) (fn _ head)))
                                         (fn kind
                                           (seek
                                             (eq
                                               (data kind
                                                 (cons recipient
                                                   (cons
                                                     (read (fn address head)
                                                       (seek
                                                         (read (fn ref output
                                                           (case (eq own ref) false (tag 1 output))))
                                                         inputs))
                                                     (cons (data action extra) closure)))))
                                             (case txTail (fn refs head))))))
                                     tail))
                                 (lt (int (head deadline))))
                               ((case action unmap
                                  (fn _ (int (case (unpack bound) (fn _ head)))))
                                (case sigs (seek (eq poster)))))
                              fail unit)))))))))))))))))))))
```

</details>

