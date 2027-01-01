s=open('v.py').read()
new=r'''
P.update({
 # u7: the hit is handed the loop, so the second search has no name; its first k is (\ _ _ I), which leaves the loop, r and t as they lie
 'u7':f(E=UE,BODY='@FIN',N1='@OP',D=r'[(case r W) (\ _ _ L L) @OUTS]',K1=r'[J (\ n _ _ _ r _ @BODY)]',
        WB=r'(\ key V _ [@OM (\ z k l (case l [J (\ a [(case [#equalsData key a] (\ L _ [L k]) (case V k)) [z z]])] @E))])'),
 # u8: the search skips two arguments itself, so it is its own first k
 'u8':f(E=UE,BODY='@FIN',N1='@OP',SITE1='[W [#headList [#tailList q]] unit unit]',D='[S unit unit S @OUTS]',K1=r'[J (\ n _ _ r _ [(\ S @BODY) [W [#headList r]]])]',
        WB=r'(\ key V _ _ k @LOOP)'),
})
if __name__'''
s=s.replace("\nif __name__",new,1); open('v.py','w').write(s)
