from itertools import product
from math import isqrt

def check(table):
    size = len(table)
    domain = range(size)
    for row in domain:
        assert table[row][row] == row
        assert sorted(table[row]) == list(domain)
        assert sorted(line[row] for line in table) == list(domain)
    for first, mid in product(domain, repeat=2):
        left, right = table[table[first][mid]], table[first]
        for last, inner in enumerate(table[mid]):
            assert (left[last] == right[inner]) == (first == mid == last)
    return table

def matrix(size, op):
    return [[op(row, col) for col in range(size)] for row in range(size)]

def quadratic(size, left, right):
    squares = {val*val % size for val in range(1,size)}
    def op(row,col):
        diff = (col-row) % size
        return (row+diff*(left if diff in squares else right)) % size
    return matrix(size,op)

def decode(text):
    return [[int(char,36) for char in row] for row in text.split()]

def displacement(table,vec):
    mod = len(table)-1
    assert sorted(vec) == list(range(mod))
    domain = range(1,mod+1)
    left = {(vec[table[0][num]-1]-vec[num-1])%mod for num in domain}
    right = {(vec[table[num][0]-1]-vec[num-1])%mod for num in domain}
    sums = {(vec[table[num].index(0)-1]+vec[num-1])%mod for num in domain}
    return left,right,sums

def blockcheck(inner,labels,offsets):
    size = len(labels)
    base = len(inner)
    domain = range(size)
    assert len(offsets)==size and all(len(row)==size for row in offsets)
    for row in domain:
        assert labels[row][row]==row and sorted(labels[row])==list(domain)
        assert sorted(line[row] for line in labels)==list(domain)
    for row,mid,col in product(domain,repeat=3):
        if row==mid==col:continue
        first,second = labels[row][mid],labels[mid][col]
        if labels[first][col]!=labels[row][second]:continue
        assert row!=mid and mid!=col and first!=col and row!=second
        assert (offsets[row][mid]+offsets[first][col]
                -offsets[mid][col]-offsets[row][second])%base
    def op(first,second):
        row,left = divmod(first,base)
        col,right = divmod(second,base)
        if row==col:return row*base+inner[left][right]
        return labels[row][col]*base+(left+right+offsets[row][col])%base
    return matrix(size*base,op)

def verify_joins():
    for order,(copies,base,layout,shifts,coordinates) in stars.items():
        assert copies in (3,5) and len(coordinates)==copies
        table = blockcheck(seeds[base],decode(layout),decode(shifts))
        mod = len(table)-1
        assert mod>4 and order==copies*mod+1
        used = set()
        for step,bias,*prefix in coordinates:
            assert len(prefix)==base-1
            vec = prefix+[(step*idx+bias)%mod for idx in range(base-1,mod)]
            left,right,sums = displacement(table,vec)
            support = left | right | (sums if copies==3 else set())
            assert not (support & used)
            used.update(support)
    for order,(count,base) in shared.items():
        labels = skeletons[count]
        assert len(labels)==count and order==count*(base-1)+1
        for row,col in product(range(count),repeat=2):
            if row==col:continue
            assert labels[row][labels[row][col]]!=col
            assert labels[labels[col][row]][row]!=col
            assert labels[col][labels[row][col]]!=row
        (leftA,rightA,_),(leftB,rightB,_),(leftC,rightC,_) = [
            displacement(seeds[base],vec) for vec in coords[base]]
        assert not (leftA & leftC or rightB & rightC or rightA & leftB)

def verify_affine(mod,order,permutation,abscissa):
    assert all(mod%div for div in range(2,isqrt(mod)+1)) and mod>2
    assert 1<=order-17*mod<=mod
    assert sorted(permutation)==list(range(18))
    assert len(abscissa)==len(set(abscissa))==18 and set(abscissa)<=set(range(mod))
    small = seeds[17]
    big = check(matrix(18,lambda row,col:permutation.index(
        seeds[18][permutation[row]][permutation[col]])))
    def outputs(row,col):
        return {table[row][col] for table in (small,big) if max(row,col)<len(table)}
    rows = [(0,1,3),(1,2,4),(3,2,5),(0,4,5)]
    banned = [set() for idx in range(17)]
    for first,mid,last in product(range(18),repeat=3):
        for left,right in product(outputs(first,mid),outputs(mid,last)):
            for final in outputs(left,last) & outputs(first,right):
                word = (first,mid,last,left,right,final)
                if len(set(word))==1:continue
                same = [row for row in rows if word[row[0]]==word[row[1]]]
                if not same:
                    start,center,end,one,two,both = [abscissa[idx] for idx in word]
                    assert ((both-one)*(two-start)*(end-center)
                            -(both-start)*(two-center)*(end-one))%mod
                else:
                    only, = same
                    label = word[only[0]]
                    assert label<17
                    outside = [next(set(row) for row in rows if row!=only and pos in row)
                               for pos in only]
                    alpha,beta,gamma = [abscissa[word[next(iter(pair & other))]]
                          for pair,other in zip(outside,outside[1:]+outside[:1])]
                    vert = abscissa[label]
                    assert len({alpha,beta,gamma,vert})==4
                    banned[label].add((vert-gamma)*(beta-alpha)*pow(
                        (vert-alpha)*(beta-gamma),-1,mod)%mod)
    squares = {val*val%mod for val in range(1,mod)}
    nonsquare = next(num for num in range(1,mod) if num not in squares)
    pending = list(range(17))
    for left in range(2,mod):
        for right in range(left+1,mod):
            eligible = [idx for idx in pending if not ({left,right} & banned[idx])]
            if not eligible:continue
            if left*right%mod not in squares or (left-1)*(right-1)%mod not in squares:continue
            table = quadratic(mod,left,right)
            if any(table[table[0][mid]][end]==table[0][table[mid][end]]
                   for mid in (1,nonsquare) for end in range(mod)):continue
            check(table)
            for idx in eligible:pending.remove(idx)
            if not pending:return
    assert not pending


seeds = {
    9:check(decode('036274185 714508326 582631740 428360517 650147832 173825064 841752603 265083471 307416258')),
    16:check(decode('0c946a2b1e83f7d5 c1da57b362f9480e 4d2eb60cf738a591 d5e3fc7128049b6a 2e6f48d0b3915ac7 13f7859e0c4a26bd f248096ae1d5b37c b83591a7df2e6c40 960b7f5d841ce2a3 ea71c0864952df3b 7fb02d19c5a63e84 a08c13e25d6b74f9 3b19d24fa6e7c058 84c2ae359b7f0d16 695d3bf47ac081e2 57a6e4c830bd192f')),
    17:check(decode('0487g6e5f2c3b1a9d e159807f6g3d4c2ba bf26a918g704e5d3c dcg37ba290815f6e4 5ed048cb3a1926g7f g6fe159dc4b2a3708 907gf26aed5c3b481 2a180g37bfe6d4c59 a3b291048cgf7e5d6 7b4c3a2159d0g8f6e f8c5d4b326ae109g7 8g9d6e5c437bf21a0 190ae7f6d548cg32b c2a1bf8g7e659d043 4d3b2cg908f76ae15 65e4c3d0a19g87bf2 376f5d4e1b2a098cg')),
    18:check(decode('02493e1agfhc58d76b h135a4f2bcg9d60e87 c9246b5g38dhae71f0 4da357c6h10e9bf82g 95eb468d7h21facg03 8a6fc570e4932gbdh1 f0b7gd68125a43hce9 2g1c8he70a36b549df 13h2d09f8gb47c65ae d7c8f3be296g0h541a 3e8d0g4cfba7h19652 g4f0e1h5d3cb892a76 eh5g1f29674dc0a3b8 7f96h2g3a085ed1b4c b8ga793h4d106fe2c5 5c0hb8a496e217gf3d a6d19c0b5e7f328hg4 6b7e2ad1c5f8g4309h')),
    19:check(decode('05ci16bga73hf28e49d e16d027chb84ig39f5a bf27e138dic950h4ag6 7cg38f249e0da61i5bh i8dh49g35af1eb7206c d09ei5ah46bg2fc8317 8e1af06bi57ch3gd942 39f2bg17c068di4hea5 64ag3ch28d179e05ifb c75bh4di39e28af160g hd86ci5e04af39bg271 2ie97d06f15bg4ach38 930fa8e17g26ch5bdi4 5a41gb9f28h37di6ce0 16b52hcag39i48e07df g27c63idbh4a059f18e fh38d740eci5b16ag29 agi49e851fd06c27bh3 4bh05af962ge17d38ci')),
    20:check(decode('0be5aif8724gjhc31d96 31cf6bjg9875haid42e0 942dg7cah0186ibje53f 1053eh8dbig297jcaf64 j2164fi9ec5h308adbg7 da3275gj0f86i419bech geb4386ha1i97j520cfd 2hfc5497ibej08a631dg c3igd6508jhfa19b742e ad4jhe7619figb20c853 e6972db3jga14f085ihc hf7083ec4adb25g196ji big8194fd5jec36h207a 6cjh9205gebafd47i318 f7dai0316h9cbge58j42 ig8ebj142730dchf69a5 8jh9fca253641edig70b 49ai0gdb36c752fejh81 750bj1hec42d863gfai9 5861ca2ifd03e974hgbj')),
    21:check(decode('0218c74eh6k3gj5iadb9f g1329d85fi704hk6jbeca bh243ae96gj815i07kcfd eci354bfa7hk926j180dg hfdj465cgb8i0a37k291e figek576dhc9j1b4803a2 3gjhf0687eidak2c5914b c4hkig1798fjeb03d6a25 6d5i0jh28a9gkfc14e7b3 47e6j1ki39bah0gd25f8c d58f7k20j4acbi1he36g9 ae69g8031k5bdcj2if47h ibf7ah914206cedk3jg58 9jcg8bia25317dfe04kh6 7akdh9cjb36428egf150i j8b0eiadkc47539fhg261 2k9c1fjbe0d5864agih37 830ad2gkcf1e6975bhji4 5941be3h0dg2f7a86cikj k6a52cf4i1eh3g8b97dj0 107b63dg5j2fi4h9ca8ek')),
    23:check(decode('0369cmih14l7dgbk2f8aj5e f147ad0ji25m8ehcl3g9bk6 7g258be1kj3609fidm4hacl m8h369cf2lk471agje05ibd e09i47adg3ml582bhkf16jc df1aj58beh40m693cilg27k leg2bk69cfi5107a4djmh38 9mfh3cl7adgj6218b5ek0i4 5a0gi4dm8behk7329c6fl1j k6b1hj5e09cfil843ad7gm2 3l7c2ik6f1adgjm954be8h0 14m8d3jl7g2behk0a65cf9i j2509e4km8h3cfil1b76dga bk361af5l09i4dgjm2c87eh icl472bg6m1aj5ehk03d98f gjdm583ch702bk6fil14ea9 ahke0694di813cl7gjm25fb cbilf17a5ej924dm8hk036g hdcjmg28b6fka35e09il147 8iedk0h39c7glb46f1ajm25 69jfel1i4ad8hmc57g2bk03 47akgfm2j5be9i0d68h3cl1 258blhg03k6cfaj1e79i4dm')),
    24:check(decode('0c3da98j5mhkf647nb2ige1l l1d4eba9k6nimg758c03jhf2 jm2e5f0bal7c3nh869d14kig dkn3f6g10bm8h4ci97ae25lj 9elc4g7h210nki5dja8bf36m cafmd5h8i321nlj6ekb90g47 2dbgne6i9j438cmk7fl0a1h5 43e0hcf7jak569dnl8gm1b2i 654f1idg8kblj7aecm9hn203 m765g2jeh9l04k8bfdnaic31 1n876h3kfiam25l90gecbjd4 n2c987i4lgjb536ma1hfd0ke 3igjbne642d9c0f1mlk7ha58 a4jhk0cf753e9d1g2nml8ib6 fb5kil1dg8647ae2h3cnm9j0 5g06ljm2eh9718bf3i4dcnak 86h17mkn3fial290g4j5edcb b97i28nlc4gj0m3a1h5k6fed k0a8j39cmd5he1n4b2i6l7gf il1b9k4adne6gf2c503j7m8h 7jm20al5becfihg3d614k8n9 g8kn31bm60fdajih4e725l9c eh9lc420n71gdbkji5f836ma hfiamd531c82be0lkj6g947n')),
    25:check(decode('05afkd72omliej491bgch863n l16bgne83k0mjafd52choi974 hm27cloa94g1nfbie63d0kj58 din380mkb5ch2ogeja7491lf6 9ejo461nlchdi3k0afb8752mg mdb835afk0ic7421njo9e6glh 4nec916bgl3jd8052ofkia7hm 50oadm27ch14fe9l63kgnjb8i e61kbin38d520gahm74ljofc9 ca72lejo49b631hmin805fkgd jbl1m2igd8afk05nhc9763o4e nfcm293jhe6bgl18oid5a74k0 3ogdna54fi27chm69kje1b80l o4khejb60gn38dia75lfm2c91 ak0lihfc71jo49egb86m2n3d5 b849jog1627nlidfk05a3mhec fc9053kh27e8omjbgl16d4nia 6gd5184li3fa9kn7chm2be0oj 27he6490mjogb5l38dinfca1k 738iaf051nmkhc6o49ejlgdb2 82mjhgd9eo4l6b7c31nik05af i93nfkhe5a80m7cjd42ogl16b gj54oblia6d91n8kfe03chm27 khf607cmjb9e52o4lga18din3 1lig7c8dnfk5a6320mhb49ejo')),
    28:check(decode('0e3f6gcap8or7jq9bm5ndi4h1l2k k1f4g7hdbq9pe8lracn6o0j5i2m3 9l2g5h8i0craqf4mebdo7p1k6j3n gam3h6i9j1debro5nfc0p8q2l7k4 ehbn4i7jak20fc5p6ogd1q9r3m8l dfico5j8kbl31gm6q7ph02rae4n9 h0gjdp6k9lcm42an7r8qi13ebf5o 3i1hk0q7lamdn5pbo8e9rj24fcg6 64j2il1r8mbn0o7qcp9faek35gdh p75k3jm2e9nco1i8rdqagbfl46h0 2q86l4kn3faodp1j9e0rbhcgm57i q3r97m5lo4gbp0j2kaf1ecidhn68 1r4ea8n6mp5hcq9k3lbg2fdj0io7 r2e5fb9o7nq6id8al4mch3g0k1jp cnp8j9r4i3f7g6e0h1k2qobmadl5 7doq9kae5j4g8h6f1i2l3rpcnb0m i80pralbf6k5h9n7g2j3m4eqdoc1 aj91qebmcg7l6i2o8h3k4n5fr0pd jbka2rfcndh8m703p9i4l5o6ge1q 8kclb3egdo0i9nr14qaj5m6p7hf2 o9ldmc4fh0p1ja3e25rbk6n7q8ig bpam0nd5gi1q2kh4f36ecl7o8r9j lcqbn1o06hj2r3ki5g47fdm8p9ea 4mdrco2p17ik3eblj6h58g0n9qaf f5n0edp3q28jl4gcmk7i69h1oarb 5g6o1f0q4r39kmchdnl8j7ai2pbe n6h7p2g1r5e4alfdi0om9k8bj3qc mo7i8q3h2e6f5bdg0j1pnal9ck4r')),
    29:check(decode('03m4cfil1rn5ga9kjdo62s8behp7q r14n5dgjm2so6hbalkep7309cfiq8 9s25o6ehkn30p7icbmlfq841adgjr sa036p7filo41q8jdcnmgr952behk l0b147q8gjmp52r9kedonhsa63cfi jm1c258r9hknq63salfepoi0b74dg hkn2d369sailor740bmgfqpj1c85e filo3e47a0bjmps851cnhgrqk2d96 7gjmp4f58b1cknq0962doihsrl3ea b8hknq5g69c2dlor1a73epji0sm4f gc9ilor6h7ad3emps2b84fqkj10n5 6hdajmps7i8be4fnq03c95grlk21o p7iebknq08j9cf5gor14da6hsml32 3q8jfclor19kadg6hps25eb7i0nm4 54r9kgdmps2albeh7iq036fc8j1on o65salhenq03bmcfi8jr147gd9k2p qp760bmifor14cndgj9ks258heal3 4rq871cnjgps25doehkal0369ifbm n5sr982dokhq036epfilbm147ajgc do60sa93eplir147fqgjmcn258bkh iep710ba4fqmjs258grhkndo369cl mjfq821cb5grnk0369hsiloep47ad enkgr932dc6hsol147ai0jmpfq58b cfolhsa43ed7i0pm258bj1knqgr69 adgpmi0b54fe8j1qn369ck2lorhs7 8behqnj1c65gf9k2ro47adl3mpsi0 19cfirok2d76hgal3sp58bem4nq0j k2adgjspl3e87ihbm40q69cfn5or1 2l3behk0qm4f98jicn51r7adgo6ps')),
    31:check(decode('05atkpr49ej3nc8lius27h6qf1odgmb c16bulqs5afk4od9mj0t38i7rg2pehn od27c0mrt6bgl5peank1u49j8sh3qfi jpe38d1nsu7chm6qfbol205ak9ti4rg hkqf49e2ot08din7rgcpm316blauj5s tilrg5af3pu19ejo8shdqn427cmb0k6 7ujmsh6bg4q02afkp9tiero538dnc1l m80knti7ch5r13bglqaujfsp649eod2 3n91louj8di6s24chmrb0kgtq75afpe f4oa2mp0k9ej7t35dinsc1lhur86bgq rg5pb3nq1lafk8u46ejotd2mi0s97ch ish6qc4or2mbgl9057fkpue3nj1ta8d ejti7rd5ps3nchma168glq0f4ok2ub9 afkuj8se6qt4odinb279hmr1g5pl30c dbgl0k9tf7ru5pejoc38ains2h6qm41 2echm1laug8s06qfkpd49bjot3i7rn5 63fdin2mb0h9t17rglqe5ackpu4j8so p74gejo3nc1iau28shmrf6bdlq05k9t uq85hfkp4od2jb039tinsg7cemr16la b0r96iglq5pe3kc14aujoth8dfns27m nc1sa7jhmr6qf4ld25b0kpui9egot38 9od2tb8kins7rg5me36c1lq0jafhpu4 5ape3uc9ljot8sh6nf47d2mr1kbgiq0 16bqf40damkpu9ti7og58e3ns2lchjr s27crg51ebnlq0auj8ph69f4ot3mdik lt38dsh62fcomr1b0k9qi7ag5pu4nej kmu49eti73gdpns2c1larj8bh6q05of gln05afuj84heqot3d2mbsk9ci7r16p qhmo16bg0k95ifrpu4e3nctladj8s27 8rinp27ch1la6jgsq05f4odumbek9t3 49sjoq38di2mb7khtr16g5pe0ncflau')),
}

row19 = [0,2,4,7,18,15,9,12,17,16,8,5,1,6,13,11,3,14,10]
skeletons = {
    19:check(matrix(19,lambda row,col:(row+row19[(col-row)%19])%19)),
    41:check(quadratic(41,3,11)),
    45:check(blockcheck(seeds[9],matrix(5,lambda row,col:3*(row+col)%5),
                        matrix(5,lambda row,col:row)))
}
coords = {
    18: [[7, 8, 10, 13, 15, 3, 9, 14, 11, 5, 4, 1, 0, 16, 12, 2, 6], [3, 14, 11, 9, 8, 13, 4, 10, 15, 6, 5, 7, 16, 12, 2, 0, 1], [13, 8, 2, 10, 9, 3, 11, 5, 1, 6, 15, 7, 12, 4, 0, 14, 16]],
    20: [[12, 0, 11, 18, 9, 7, 1, 10, 13, 4, 15, 14, 2, 5, 17, 6, 8, 3, 16], [7, 0, 6, 18, 13, 1, 3, 14, 16, 15, 9, 11, 10, 8, 4, 12, 2, 5, 17], [7, 10, 12, 2, 11, 15, 5, 13, 14, 1, 3, 8, 6, 9, 4, 0, 17, 18, 16]],
}
shared = {
    362: (19, 20),
    698: (41, 18),
    766: (45, 18),
}
affine = {
    1094: (61, [9, 17, 12, 4, 15, 16, 1, 11, 5, 10, 14, 2, 8, 13, 6, 3, 0, 7], [48, 49, 22, 4, 25, 38, 0, 40, 44, 28, 42, 43, 33, 50, 18, 11, 13, 24]),
    1238: (71, [1, 4, 3, 14, 11, 6, 15, 8, 2, 12, 9, 13, 10, 16, 17, 7, 0, 5], [11, 31, 16, 27, 2, 50, 42, 68, 41, 52, 1, 66, 40, 35, 45, 44, 3, 24]),
    1262: (73, [1, 4, 3, 14, 11, 6, 15, 8, 2, 12, 9, 13, 10, 16, 17, 7, 0, 5], [29, 22, 39, 64, 49, 15, 12, 38, 66, 71, 42, 1, 30, 21, 61, 0, 63, 67]),
    1838: (103, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17], [71, 59, 20, 24, 21, 46, 54, 97, 84, 48, 87, 90, 51, 44, 27, 91, 81, 72]),
}
stars = {
    202: (3, 17, '0231 3102 1320 2013', '0100 g015 0700 0ge0', [[3, 11, 41, 23, 50, 53, 29, 32, 11, 17, 14, 26, 35, 38, 47, 56, 20, 44], [44, 5, 5, 41, 20, 49, 3, 47, 66, 22, 64, 1, 24, 43, 62, 26, 18, 45], [20, 51, 17, 23, 30, 10, 24, 50, 4, 43, 51, 63, 57, 37, 3, 64, 16, 44]]),
    214: (3, 9, '02345671 21576340 34251706 45637012 56704123 67120534 73012465 10463257', '00000000 10747230 20058306 11505066 23800378 12560024 27074307 30556300', [[30, 22, 30, 22, 60, 11, 52, 41, 0, 19], [48, 49, 49, 53, 28, 5, 51, 26, 30, 3], [1, 68, 2, 69, 4, 70, 0, 1, 3, 68]]),
    226: (3, 19, '0312 2130 3021 1203', '0000 0071 i002 19i0', [[43, 68, 69, 5, 26, 38, 37, 59, 15, 36, 27, 6, 48, 16, 58, 47, 4, 68, 70, 49], [37, 42, 1, 3, 35, 72, 71, 40, 34, 42, 37, 2, 4, 41, 0, 39, 38, 36, 74, 73], [34, 69, 62, 55, 14, 47, 27, 7, 28, 21, 34, 48, 41, 68, 61, 69, 20, 13, 0, 54]]),
    274: (3, 23, '0231 3102 1320 2013', '0001 000h m201 0m20', [[12, 19, 12, 36, 31, 48, 84, 60, 89, 43, 24, 79, 67, 17, 53, 41, 77, 55, 65, 29, 19, 5, 72, 0], [62, 77, 81, 10, 68, 85, 43, 23, 52, 39, 27, 6, 77, 56, 35, 2, 89, 19, 60, 31, 64, 48, 14, 72], [17, 86, 12, 34, 11, 68, 74, 23, 80, 57, 29, 45, 85, 17, 28, 86, 51, 79, 62, 63, 6, 46, 40, 0]]),
    298: (3, 20, '02413 41302 13240 24031 30124', '00000 j020c 1e0c0 0600j 008c0', [[49, 54, 50, 46, 0, 97, 53, 51, 49, 95, 52, 45, 48, 2, 98, 4, 1, 96, 47, 54, 3], [40, 56, 39, 20, 1, 60, 96, 98, 37, 41, 43, 79, 62, 83, 22, 81, 77, 3, 58, 18, 56], [71, 40, 44, 14, 70, 42, 55, 98, 27, 1, 85, 57, 59, 72, 31, 29, 40, 16, 87, 12, 83]]),
    334: (3, 16, '0234561 3145620 6421305 5613042 2560413 1306254 4052136', '0000000 006e040 060db0b 0b40033 0d100b9 080170e 003db10', [[86, 32, 90, 32, 104, 15, 4, 54, 18, 68, 7, 79, 93, 65, 29, 40, 43], [28, 68, 43, 96, 41, 69, 70, 99, 98, 15, 13, 71, 16, 97, 14, 68, 42], [73, 47, 0, 108, 38, 3, 6, 44, 35, 9, 76, 79, 73, 82, 47, 41, 70]]),
    358: (3, 24, '02341 21403 43210 14032 30124', '00000 00308 040i0 nk00a 10la0', [[65, 69, 80, 92, 114, 37, 102, 71, 59, 5, 91, 26, 81, 48, 70, 69, 6, 49, 60, 38, 27, 103, 15, 113, 16], [80, 69, 1, 118, 36, 116, 110, 34, 114, 42, 112, 75, 3, 83, 44, 38, 32, 71, 40, 73, 69, 81, 79, 30, 77], [50, 82, 25, 56, 113, 49, 13, 6, 106, 82, 118, 61, 80, 18, 11, 63, 37, 87, 111, 44, 75, 30, 68, 94, 99]]),
    382: (3, 16, '02345671 21567340 35276104 46731052 53104726 67420513 74013265 10652437', '00000000 10f669f0 2a039501 15708007 2a200a1b 158a000b 2f0cce01 30996f80', [[125, 28, 0, 28, 6, 22, 18, 20, 16, 24, 10, 14, 12, 4, 8, 26, 2], [104, 103, 92, 81, 58, 35, 11, 34, 57, 23, 46, 103, 104, 115, 0, 80, 69], [116, 37, 4, 109, 76, 21, 43, 10, 87, 54, 98, 65, 26, 120, 37, 15, 32]]),
    454: (3, 19, '02345671 21653740 34276105 46537012 57104236 63710524 75021463 10462357', '00000000 105g96g0 2i0h430d 1100a0h5 201000g8 16bb003d 2707ig0d 30i6c9g0', [[53, 90, 106, 122, 8, 32, 114, 90, 77, 53, 130, 69, 45, 61, 85, 24, 98, 0, 143, 16], [78, 107, 74, 137, 107, 49, 112, 54, 59, 64, 147, 69, 127, 142, 117, 44, 122, 34, 132, 39], [43, 77, 141, 77, 119, 76, 75, 140, 53, 98, 97, 32, 118, 12, 10, 54, 55, 120, 33, 11]]),
    502: (3, 24, '0234561 3145620 6521304 5613042 2360415 1406253 4052136', '0000000 00milc0 020m506 0gd00ba 0fh0038 0909407 0033he0', [[81, 20, 157, 5, 20, 76, 56, 86, 61, 71, 101, 162, 152, 137, 147, 51, 142, 132, 10, 91, 0, 66, 96, 81, 15], [95, 65, 65, 157, 108, 82, 111, 56, 105, 62, 36, 134, 16, 85, 33, 131, 13, 128, 88, 160, 151, 10, 154, 59, 39], [14, 41, 0, 97, 42, 140, 70, 125, 55, 112, 98, 28, 139, 154, 14, 83, 84, 56, 15, 153, 41, 111, 69, 1, 126]]),
    526: (3, 16, '023456789a1 319682a4750 a3291486507 58a36791024 25174a30689 7981250a463 4a783069215 965a0327148 6740a915832 14027853a96 8065914237a', '00000000000 00d9583caf0 04033a12f0d 0630c3e603e 07c104507de 0612b00a102 00c7c00ec66 022c0bd0328 0ee0f3310e9 010521e5c03 00980c393c0', [[118, 68, 72, 84, 133, 68, 11, 145, 137, 76, 19, 15, 129, 23, 27, 141, 80], [12, 91, 0, 36, 91, 151, 103, 139, 48, 115, 12, 24, 72, 84, 163, 127, 60], [72, 139, 25, 118, 139, 128, 87, 56, 36, 5, 97, 77, 15, 108, 159, 149, 46]]),
    538: (3, 18, '0234567891 2156798430 3821945607 4593621078 5379480162 6782059314 7415806923 8940132756 9607314285 1068273549', '0000000000 10413ef580 2d0a302500 1a001e703e 2hd4040eg6 1980001h74 29da400dba 1a905g706g 2f023h2d08 304f7c50b0', [[153, 94, 117, 114, 39, 140, 88, 166, 68, 94, 91, 16, 169, 143, 42, 36, 13, 65, 62], [94, 13, 107, 13, 49, 67, 134, 40, 116, 58, 152, 143, 76, 125, 85, 22, 161, 170, 31], [159, 170, 89, 69, 150, 149, 109, 130, 50, 70, 90, 129, 49, 110, 29, 169, 170, 10, 30]]),
    566: (5, 19, '054231 513024 402513 140352 235140 321405', '000000 00hf2g 0i084a 1f70a5 1fg605 12d5a0', [[108, 0, 88, 68, 93, 73, 43, 48, 33, 53, 78, 58, 108, 103, 28, 0, 63, 38, 83, 98], [97, 0, 81, 49, 34, 97, 82, 18, 83, 65, 50, 98, 2, 66, 33, 1, 0, 17, 99, 67], [29, 0, 29, 41, 0, 32, 6, 93, 3, 38, 12, 9, 96, 67, 64, 61, 58, 90, 35, 87], [69, 0, 75, 31, 87, 56, 69, 62, 50, 18, 6, 81, 25, 12, 106, 37, 0, 94, 43, 100], [41, 0, 10, 81, 102, 30, 19, 112, 82, 9, 0, 91, 61, 92, 50, 20, 41, 51, 71, 40]]),
    586: (3, 28, '0234561 3145620 6421305 5613042 2560413 1306254 4052136', '0000000 00cjhl0 0r07g05 0ag00jo 0lq003b 050g20j 004lld0', [[133, 150, 88, 97, 168, 53, 27, 142, 106, 71, 35, 124, 98, 115, 44, 26, 159, 62, 80, 186, 9, 133, 160, 0, 18, 151, 177, 89, 150], [74, 40, 121, 94, 108, 175, 7, 0, 40, 34, 128, 101, 14, 114, 67, 27, 54, 168, 188, 155, 148, 61, 81, 141, 74, 182, 135, 20, 47], [187, 92, 151, 95, 76, 183, 191, 143, 167, 159, 84, 44, 68, 28, 20, 87, 79, 36, 4, 60, 119, 175, 92, 52, 111, 103, 135, 127, 12]]),
    626: (5, 18, '0234561 3156024 6520143 5043612 2601435 1462350 4315206', '0000000 00fecde 0h0bbfc 0510dfe 0h0007f 0fe7a0d 0affh20', [[124, 0, 116, 118, 114, 117, 121, 112, 123, 122, 119, 109, 111, 115, 0, 120, 124, 113, 110], [109, 0, 122, 42, 58, 119, 93, 106, 26, 45, 10, 90, 61, 77, 0, 109, 74, 13, 29], [71, 0, 51, 71, 122, 31, 48, 105, 102, 119, 65, 68, 0, 88, 34, 17, 14, 85, 11], [103, 0, 15, 81, 103, 59, 23, 96, 74, 89, 0, 52, 8, 111, 37, 67, 118, 45, 30], [86, 0, 102, 1, 118, 32, 63, 71, 40, 0, 16, 110, 47, 24, 86, 55, 79, 8, 94]]),
    718: (3, 16, '023456789abcde1 3152c79e6b8da40 eb293ca6d871504 5d93184ca7e602b 237e4ad5c6901b8 76da85134e09bc2 4ce7bd6a1032985 9a682b3701d4e5c 69bde3508c4721a b48c6102395e7ad 8ec59021bda3467 d7a10ec4526b839 a51074bde328c96 180ba2e974c56d3 c046d98b251a37e', '000000000000000 0057f2bb09da770 0e0e9c48418ee05 0420401fec9c04d 00000b4bee60879 0bdaa0e73009c17 067ba000e0ddd17 0a961be0036fc6f 0cf651f00d382ab 00e887047004014 0fe4300dec02fd7 06fa0364e24029b 064059317b21092 0a064be3d9a090e 00f1edcf505c620', [[99, 92, 51, 92, 167, 184, 85, 10, 225, 27, 191, 68, 208, 44, 126, 109, 150], [3, 94, 124, 106, 127, 112, 97, 121, 103, 136, 109, 118, 130, 94, 115, 100, 133], [197, 210, 126, 197, 71, 29, 184, 42, 142, 210, 100, 155, 226, 168, 0, 84, 113]]),
    746: (5, 25, '054213 210534 432051 145320 503142 321405', '000000 o0fb1l oo0mml 01f03f o9bj0j 06gkg0', [[72, 0, 37, 124, 22, 27, 62, 0, 67, 114, 109, 94, 144, 134, 47, 104, 72, 57, 139, 99, 52, 32, 119, 42, 17, 129], [13, 0, 124, 13, 78, 85, 7, 72, 130, 46, 137, 26, 143, 0, 39, 91, 111, 33, 59, 52, 104, 98, 20, 1, 65, 117], [43, 0, 6, 26, 115, 43, 69, 66, 109, 52, 49, 92, 135, 72, 89, 23, 112, 46, 0, 95, 9, 3, 29, 129, 86, 132], [132, 0, 30, 90, 64, 56, 107, 124, 9, 94, 47, 132, 73, 77, 141, 81, 98, 145, 43, 115, 128, 111, 13, 0, 60, 26], [56, 0, 75, 1, 58, 131, 94, 38, 112, 21, 57, 95, 113, 133, 132, 96, 114, 40, 19, 0, 39, 20, 2, 56, 76, 77]]),
    866: (5, 29, '041532 513204 352410 204351 125043 430125', '000000 00nbmb 1205b4 0j70ki 1qbl0l 0m1rl0', [[20, 0, 60, 154, 34, 74, 160, 7, 14, 100, 107, 20, 27, 120, 147, 1, 134, 0, 94, 67, 87, 21, 167, 114, 80, 47, 140, 40, 127, 54], [21, 0, 84, 95, 126, 0, 100, 158, 58, 42, 16, 6, 37, 27, 21, 168, 116, 48, 63, 11, 142, 137, 105, 53, 32, 74, 121, 163, 79, 147], [107, 0, 171, 57, 155, 80, 123, 14, 7, 39, 164, 32, 73, 23, 114, 0, 82, 148, 105, 98, 64, 146, 130, 16, 121, 41, 48, 89, 107, 139], [167, 0, 77, 17, 23, 95, 53, 47, 155, 11, 119, 107, 125, 35, 41, 131, 59, 83, 29, 137, 101, 71, 161, 65, 143, 113, 89, 149, 167, 0], [68, 0, 0, 149, 44, 99, 118, 87, 31, 124, 106, 38, 161, 25, 93, 75, 62, 155, 136, 50, 19, 13, 167, 56, 130, 7, 68, 81, 143, 112]]),
    922: (3, 28, '023456789a1 31579a84260 a9287136405 5a938721046 27a14950638 78623509a14 4589106a327 964a0317582 6310a245879 140568a2793 8076249315a', '00000000000 00k6kniell0 0o04nfrfg0a 03e0g81p0kq 0ipi05i0g6l 0r4mf0097c0 03fgd00b74p 0h110ap0g45 0ca07pr30i6 0q0g0ir3503 00iir3h1i40', [[102, 5, 102, 104, 207, 304, 205, 1, 203, 202, 305, 100, 209, 306, 105, 204, 4, 2, 99, 208, 5, 201, 106, 107, 101, 0, 206, 3, 103], [39, 129, 256, 139, 251, 134, 207, 217, 105, 22, 246, 66, 56, 144, 17, 290, 178, 100, 212, 173, 285, 95, 27, 168, 295, 61, 222, 129, 183], [198, 100, 80, 258, 20, 109, 218, 40, 247, 298, 178, 49, 138, 189, 129, 100, 29, 158, 278, 169, 149, 60, 287, 198, 238, 69, 0, 89, 267]]),
    926: (5, 31, '053214 314502 132450 405321 520143 241035', '000000 00ahfq 1l0sms 0ta09r 0sk300 1l8360', [[78, 0, 129, 49, 167, 127, 78, 2, 178, 176, 51, 0, 89, 80, 156, 11, 42, 60, 69, 20, 109, 149, 118, 71, 100, 158, 98, 22, 31, 138, 40, 147], [92, 0, 177, 0, 181, 176, 85, 87, 89, 88, 90, 184, 86, 79, 81, 180, 84, 82, 80, 175, 91, 171, 78, 178, 182, 183, 174, 172, 92, 173, 179, 83], [57, 0, 157, 129, 115, 29, 100, 0, 171, 72, 16, 172, 101, 87, 2, 114, 144, 130, 173, 73, 158, 43, 58, 86, 57, 1, 143, 15, 30, 116, 44, 59], [8, 0, 47, 120, 23, 48, 160, 144, 0, 168, 32, 96, 56, 152, 104, 8, 15, 64, 31, 40, 24, 80, 176, 112, 136, 88, 184, 39, 72, 16, 128, 7], [88, 0, 167, 176, 165, 183, 113, 61, 34, 140, 158, 70, 86, 149, 88, 131, 79, 68, 156, 104, 52, 77, 25, 16, 95, 7, 174, 59, 43, 0, 147, 122]]),
    958: (3, 20, '023456789abcdef1 2186c4dabe759f30 342efab671d98c05 4b53a79dec1f2068 59f241ae3dc8067b 6a9715fcd38042be 7fba8e64250d139c 8cd9b32760e4f15a 967bec108f3254ad adc86feb09237514 b341d90f56a7e8c2 ce1d2053f46ba987 d86f0b45179eca23 e5a07239c8f1bd46 f70c3d81425a6be9 10e598c2ab4637df', '0000000000000000 1069fa9dcieg1640 2c04gj6ad12b2f08 117032g4gg4040ga 2bj20120228901ah 1eia405heje036c2 23iif40a4i07ia00 1gjhgf9070203i69 2358gjc00hd0dfhc 11eg6d21004if9gi 2921e50cfh05j09d 19i7a0aiih30jgj0 2c8000186dg301a7 1i40655fgad4c093 24047gfhf23jc603 30eehjh9e2fbcc10', [[139, 78, 53, 176, 110, 274, 315, 37, 249, 208, 28, 94, 135, 233, 290, 78, 151, 217, 69, 12, 192], [40, 198, 159, 160, 198, 278, 80, 39, 280, 240, 239, 200, 199, 0, 79, 40, 279, 120, 238, 119, 318], [212, 219, 108, 1, 314, 211, 213, 318, 104, 316, 112, 207, 217, 215, 5, 106, 209, 3, 219, 110, 102]]),
    1046: (5, 21, '0234567891 2178603945 3425879610 4603291578 5796418023 6981354207 7850926134 8049135762 9512740386 1367082459', '0000000000 10261cg6h1 2j0b73e46d 14h0c8jaki 2igh0gjh59 1hg0303c77 2ik01g0c6f 1jkbe64028 2j1b14e006 3adakb51f0', [[101, 0, 101, 94, 0, 52, 146, 66, 87, 195, 153, 167, 59, 38, 174, 160, 73, 181, 202, 45, 188, 80], [200, 0, 173, 137, 200, 128, 38, 101, 182, 146, 65, 56, 0, 164, 119, 191, 47, 155, 92, 110, 74, 83], [42, 0, 44, 171, 87, 86, 126, 43, 0, 45, 168, 85, 128, 3, 84, 127, 170, 129, 42, 1, 169, 2], [51, 0, 36, 51, 97, 138, 133, 153, 82, 148, 0, 92, 204, 199, 46, 189, 41, 102, 31, 143, 194, 87], [180, 0, 35, 128, 41, 6, 151, 163, 122, 12, 70, 0, 186, 157, 134, 93, 99, 64, 192, 180, 76, 105]]),
    1466: (5, 21, '023456789abcd1 21cda9307564b8 3b259c846d0a17 48631bad50c792 5c814db92736a0 6a07c59b41d823 7db23065ac4189 84ab0127c39d56 965ab7d184203c a346d8c209157b b579821cd6a304 c9d8630a127b45 d71024563b89ca 109c7a43b8526d', '00000000000000 10i353ii3h8i4d 2k09gb98581eca 1fg0bh04hjaeak 2ej60hec9dd375 1ff2209akc1chf 2i6a6f034cagf2 133gjhf0hk279h 27hgf1800j52g9 1j6djjf800h2j5 20b30738g00h84 10jh9jf4kc800i 2ce9ec2i8eki09 31g9jigiig1e20', [[87, 0, 101, 133, 284, 142, 188, 174, 14, 197, 252, 229, 46, 87, 110, 261, 0, 55, 23, 220, 165, 78], [216, 0, 201, 109, 248, 79, 32, 2, 263, 233, 186, 62, 278, 94, 139, 171, 124, 17, 156, 47, 216, 0], [200, 0, 242, 14, 28, 228, 200, 284, 107, 177, 214, 256, 121, 149, 56, 70, 270, 163, 0, 84, 42, 135], [9, 0, 54, 18, 0, 72, 126, 162, 63, 108, 171, 135, 27, 81, 117, 9, 36, 45, 90, 153, 144, 99], [223, 0, 262, 13, 236, 52, 96, 83, 109, 205, 166, 0, 39, 223, 192, 275, 179, 122, 26, 153, 135, 249]]),
    1486: (3, 31, '023456789abcdef1 2165adbc4ef37980 382b9756ed4f1a0c 4fa3b9e1d2c58067 598e4af376120bcd 6ced758bf320914a 7ad1f469c50eb832 8e96dfc7b03124a5 9b4f31d08c67a25e a5b7c82e09d4f613 bd5c630417a9ef28 c61a80952feb37d4 d7f20e4a5186c3b9 e3702c1fa4586d9b f4091ba2387d5ce6 10c8e23d6b9a457f', '0000000000000000 10mu3herbp51oj70 2k01rfk4aqop1d0u 1ml0oaunu0e3q0qi 2ru50c0ks9kl0g2c 1sis00co7qt050mu 2c9bn303m20r0d7n 12e0e7t000jorhn7 2kfcml100i473f9p 10pjk6rm00g8gltn 2ed9je0og00gegas 1mahh00e5ui0jj49 2c5u0hb01ct00954 1p00hdsignm5c0gd 2q04j0h87h5cb00f 304rejp41ck91o60', [[422, 470, 333, 397, 365, 251, 162, 324, 57, 178, 276, 422, 235, 89, 0, 203, 470, 73, 130, 16, 32, 219, 349, 146, 406, 292, 479, 308, 454, 381, 105, 438], [358, 75, 53, 137, 252, 22, 433, 106, 190, 199, 464, 473, 327, 62, 411, 84, 243, 31, 159, 274, 389, 0, 358, 168, 115, 380, 75, 336, 305, 221, 442, 296], [299, 73, 279, 113, 216, 83, 372, 392, 103, 186, 226, 20, 412, 299, 475, 93, 289, 422, 176, 123, 319, 0, 329, 206, 10, 30, 485, 309, 382, 402, 196, 73]]),
    1654: (3, 24, '023456789abcdefghijklm1 31jhlem2k4958igacb6f7d0 m52fklj3i167acdh94e8g0b 5fi37gak1dm8eb4962hl0jc 2k6g4mfa38hd75bcjl10e9i 7gla35ec4jk19fidm80b2h6 4ladef6b7ig931hj80c2mk5 9i58ab172kegh43m0dl6jcf 6h7ki93e8b5l4aj01mfgc2d be1mhigf598kj602d74ca3l 8cd5j4bmfea210kil3796gh d7ke6j2ihl4b09c8f5m13ag a697d3hjgf20cm1liek54b8 fj8cb7k6lm0h5da13g2i94e cbf6ga8hj0lmi2e749d315k hm4b21c50gi6l37fek9ad8j e8cjmh90d21a6kl3gfb45i7 jdml9801c63ig72kah5ebf4 gah280d9e7j4kl65bcimf13 l4e10c5gahdfm89bk63ji72 i9g0cdl4m3fjbh5e2187k6a 130ifk4dbc7e2jm65agh8l9 k0b912il65c3fg847jadhem', '00000000000000000000000 00d28f0mnd0in1djech9nl0 0l0aaahe0j45d0aeeinej0e 0ll01gf7n7e9013dmfga0hm 0meh0a3c603i9ej8d1h0djd 0kf100nakfhbnic4k207d86 0ab7fj0bill1hhd4h06fmcg 070ahlh0gc132669042481l 01dn9l550hk9kd103hg3c8k 0h0j026ln0inf2011bmjmad 0e3f2jbfd40000bba7c84f0 0150fe74631007i17k37g38 0dd8c4f7l2e00608nbgm2mh 0nc69a257k01c07mhg22kce 0ch2fk7jg0khe30njma344g 0ejhefl50jnbd2m0cf6gja1 0gnahdb063b0125i053mn4k 01nkik0gn65mjn4fc0lifj1 0e9j70917hen24b3ad03cjb 06gk09l98jdl59857250lk4 0m807k52h8dhdaljm1ie03g 0m0a8fngbl0fgelc6456401 00hj8f16cj22ij704k77ke0', [[134, 179, 313, 372, 134, 387, 238, 447, 402, 432, 253, 30, 0, 283, 521, 149, 119, 268, 15, 536, 417, 179, 298, 164, 104], [358, 248, 301, 438, 466, 220, 108, 494, 136, 550, 413, 80, 192, 27, 273, 245, 385, 164, 55, 357, 410, 52, 522, 248, 329], [281, 376, 205, 387, 376, 106, 464, 172, 117, 431, 161, 216, 183, 194, 139, 453, 442, 398, 128, 475, 150, 497, 420, 486, 409]]),
}

assigned = [10, 14, 22, 26, 34, 38, 46, 58, 62, 74, 82, 86, 94, 106, 118, 122, 134, 142, 146, 158, 166, 178, 194, 202, 206, 214, 218, 226, 254, 262, 274, 278, 298, 302, 314, 326, 334, 358, 362, 382, 386, 394, 398, 422, 446, 454, 458, 482, 502, 526, 538, 542, 554, 566, 586, 614, 626, 662, 674, 698, 718, 734, 746, 758, 766, 794, 842, 866, 878, 914, 922, 926, 958, 974, 1046, 1094, 1238, 1262, 1466, 1486, 1654, 1838]
assert all(len(table)==size for size,table in seeds.items())
verify_joins()
for order,(mod,perm,vec) in affine.items():
    verify_affine(mod,order,perm,vec)
    assert order-17*mod in (13,21,31,57,87)
positive = set(stars) | set(shared) | set(affine)
assert len(assigned)==len(set(assigned))==82 and positive<=set(assigned)
assert len(positive)==len(stars)+len(shared)+len(affine)
print(len(stars),len(shared),len(affine),len(positive),len(assigned)-len(positive))
print(sorted(positive))
print(sorted(set(assigned)-positive))
