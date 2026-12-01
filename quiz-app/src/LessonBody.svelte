<script>
  // Study summaries per meeting. Edit the markup of a meeting here.
  let { t } = $props();
</script>

{#if t === 'm2'}
  <p>Dipakai untuk menyatakan <b>fakta</b> dan <b>rutinitas sehari-hari</b>.</p>
  <div><h4 class="label">Rumus</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th></th><th>Verbal (ada kata kerja)</th><th>Nominal (tanpa kata kerja)</th></tr>
    <tr><td>(+)</td><td><span class="pat">S + V1(s/es) + O</span><br><span class="ex">He leaves for work at 7.30 a.m.</span></td><td><span class="pat">S + am/is/are + ANA</span><br><span class="ex">I am a morning person.</span></td></tr>
    <tr><td>(−)</td><td><span class="pat">S + don’t/doesn’t + V1 + O</span><br><span class="ex">I don’t leave for work at 7.30 a.m.</span></td><td><span class="pat">S + am/is/are + not + ANA</span><br><span class="ex">She isn’t a nighthawk.</span></td></tr>
    <tr><td>(?)</td><td><span class="pat">Do/Does + S + V1 + O?</span><br><span class="ex">Do you leave for work at 7.30 a.m.?</span></td><td><span class="pat">Am/Is/Are + S + ANA?</span><br><span class="ex">Is she a nighthawk?</span></td></tr>
  </tbody></table></div></div>
  <p class="note"><b>Ingat:</b> I/you/we/they → V1 dan do/don’t. He/she/it → V1 + s/es dan does/doesn’t. Setelah does/doesn’t, kata kerja kembali ke V1 (<i>She doesn’t eat</i>). ANA = adjective, noun, adverb.</p>
  <div><h4 class="label">Adverbs of frequency</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Adverb</th><th>%</th><th>Arti</th><th>Contoh</th></tr>
    <tr><td>always</td><td>100%</td><td>selalu</td><td class="ex">I always drink lots of water.</td></tr>
    <tr><td>usually</td><td>90%</td><td>biasanya</td><td class="ex">I usually drive to work.</td></tr>
    <tr><td>normally / generally</td><td>80%</td><td>umumnya</td><td class="ex">I normally swim after work.</td></tr>
    <tr><td>often / frequently</td><td>70%</td><td>sering</td><td class="ex">I often go out for dinner.</td></tr>
    <tr><td>sometimes</td><td>50%</td><td>kadang-kadang</td><td class="ex">I sometimes play tennis on the weekend.</td></tr>
    <tr><td>occasionally</td><td>20%</td><td>sesekali</td><td class="ex">I occasionally eat Japanese food.</td></tr>
    <tr><td>hardly ever</td><td>10%</td><td>hampir tidak pernah</td><td class="ex">I hardly ever eat Korean food.</td></tr>
    <tr><td>rarely / almost never</td><td>5%</td><td>jarang</td><td class="ex">I rarely go sailing.</td></tr>
    <tr><td>never</td><td>0%</td><td>tidak pernah</td><td class="ex">I never go out dancing.</td></tr>
  </tbody></table></div>
  <p>Posisinya <b>sebelum kata kerja utama</b> (<i>I usually drive</i>) tetapi <b>setelah to be</b> (<i>I’m always hungry</i>).</p></div>
  <div><h4 class="label">Vocabulary</h4>
  <ul class="tags"><li>wake up</li><li>take a shower</li><li>prepare breakfast</li><li>have breakfast/lunch/dinner</li><li>leave for work</li><li>take the bus/subway</li><li>arrive at work</li><li>check emails</li><li>have coffee</li><li>come back home</li><li>meet up with friends</li><li>do chores</li><li>tidy up the house</li><li>go exercising</li></ul></div>
  <div><h4 class="label">Idioms</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><td><b>call it a day</b></td><td>berhenti bekerja untuk hari itu</td><td class="ex">Once we get this shipped, we can call it a day.</td></tr>
    <tr><td><b>make (someone’s) day</b></td><td>membuat seseorang senang</td><td class="ex">Getting compliments at work always makes my day!</td></tr>
  </tbody></table></div></div>
{:else if t === 'm3'}
  <p>Dipakai untuk menceritakan <b>kejadian di masa lalu</b> yang sudah selesai.</p>
  <div><h4 class="label">Rumus</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th></th><th>Verbal</th><th>Nominal</th></tr>
    <tr><td>(+)</td><td><span class="pat">S + V2</span><br><span class="ex">I went to Jakarta last night.</span></td><td><span class="pat">S + was/were + ANA</span><br><span class="ex">I was there last week.</span></td></tr>
    <tr><td>(−)</td><td><span class="pat">S + didn’t + V1</span><br><span class="ex">I didn’t go to Jakarta last night.</span></td><td><span class="pat">S + was/were + not + ANA</span><br><span class="ex">I wasn’t there last week.</span></td></tr>
    <tr><td>(?)</td><td><span class="pat">Did + S + V1?</span><br><span class="ex">Did you go to Jakarta last night?</span></td><td><span class="pat">Was/Were + S + ANA?</span><br><span class="ex">Were you there last week?</span></td></tr>
  </tbody></table></div></div>
  <p class="note"><b>Ingat:</b> I/he/she/it → was, you/we/they → were. Setelah <i>didn’t</i> atau <i>Did</i>, kata kerja kembali ke V1: <span class="wrong">didn’t went</span> → <span class="right">didn’t go</span>.</p>
  <div class="cols">
    <div><h4 class="label">Regular verbs (+ed)</h4><p>walk → walked · talk → talked · visit → visited · cry → cried · study → studied</p></div>
    <div><h4 class="label">Irregular verbs</h4><p>go → went · eat → ate · drink → drank · buy → bought · forget → forgot · fall → fell · break → broke · wake → woke</p></div>
  </div>
  <div><h4 class="label">Keterangan waktu</h4>
  <ul class="tags"><li>yesterday</li><li>last night / week / month</li><li>two days ago</li><li>three years ago</li><li>this morning (jika pagi sudah lewat)</li><li>on Monday</li><li>on my birthday</li><li>in 2000 / in March</li></ul></div>
  <div><h4 class="label">Phrasal verbs dengan “over”</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><td><b>sleep over</b></td><td>menginap</td><td><b>oversleep</b></td><td>ketiduran</td></tr>
    <tr><td><b>come over</b></td><td>berkunjung</td><td><b>overcome</b></td><td>mengatasi</td></tr>
    <tr><td><b>take over</b></td><td>mengambil alih</td><td><b>overtake</b></td><td>menyalip</td></tr>
    <tr><td><b>think over</b></td><td>berpikir ulang</td><td><b>overthink</b></td><td>berpikir berlebihan</td></tr>
  </tbody></table></div></div>
{:else if t === 'm4'}
  <div><h4 class="label">Menanyakan rencana</h4>
  <ul class="tags"><li>Got any plans for tomorrow?</li><li>What’s your plan for tomorrow?</li><li>Have you got anything on Monday?</li><li>What’s happening tomorrow?</li><li>What are you going to do tomorrow?</li><li>Do you have any plans for tomorrow?</li></ul></div>
  <div><h4 class="label">will vs be going to</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th></th><th>will</th><th>be going to</th></tr>
    <tr><td>Fungsi</td><td>Keputusan yang dibuat <b>saat itu juga</b></td><td><b>Rencana</b> atau perkiraan yang sudah ada sebelumnya</td></tr>
    <tr><td>Rumus</td><td><span class="pat">S + will + V1</span></td><td><span class="pat">S + am/is/are + going to + V1</span></td></tr>
    <tr><td>Negatif</td><td><span class="pat">will not / won’t + V1</span></td><td><span class="pat">am/is/are + not going to + V1</span></td></tr>
    <tr><td>Contoh</td><td class="ex">This tastes bland. I’ll add some salt.<br>It’s already 9 PM. I’ll call a taxi now.</td><td class="ex">Next weekend, I’m going to visit my grandmother.<br>I’m not going to eat junk food this month.</td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Contoh dialog</h4>
  <p>A: Hot or cold?<br>B: <i>I’ll have</i> the hot one, please. <span class="right">(spontan → will)</span></p>
  <p>A: Have you got anything planned for the next holiday?<br>B: <i>I’m going to go</i> to my parents’ house. <span class="right">(sudah direncanakan → going to)</span></p></div>
{:else if t === 'm5'}
  <p>Dipakai untuk kejadian yang <b>sedang berlangsung saat ini</b> dan <b>tindakan sementara</b>.</p>
  <div><h4 class="label">Rumus</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th></th><th>Verbal</th><th>Nominal</th></tr>
    <tr><td>(+)</td><td><span class="pat">S + am/is/are + V-ing</span><br><span class="ex">I am doing my English assignment now.</span></td><td><span class="pat">S + am/is/are + being + ANA</span><br><span class="ex">I am being the centre of attention now.</span></td></tr>
    <tr><td>(−)</td><td><span class="pat">S + am/is/are + not + V-ing</span><br><span class="ex">I am not doing my English assignment now.</span></td><td><span class="pat">S + am/is/are + not + being + ANA</span></td></tr>
    <tr><td>(?)</td><td><span class="pat">Am/Is/Are + S + V-ing?</span><br><span class="ex">Are you doing your English assignment now?</span></td><td><span class="pat">Am/Is/Are + S + being + ANA?</span></td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Keterangan waktu</h4><ul class="tags"><li>now</li><li>right now</li><li>at the moment</li><li>these days</li><li>Look!</li></ul></div>
  <div><h4 class="label">Kesalahan umum</h4>
  <ul>
    <li><span class="wrong">He is type the report.</span> → <span class="right">He is typing the report.</span></li>
    <li><span class="wrong">She writing an email now.</span> → <span class="right">She is writing an email now.</span></li>
    <li><span class="wrong">They is discussing the strategy.</span> → <span class="right">They are discussing the strategy.</span></li>
    <li><span class="wrong">Is she attends the training now?</span> → <span class="right">Is she attending the training now?</span></li>
    <li><span class="wrong">Are they preparing the presentation yesterday?</span> → <span class="right">… now?</span></li>
  </ul></div>
  <div><h4 class="label">Pengganti “very”</h4>
  <ul class="tags"><li>very happy → thrilled</li><li>very sad → heartbroken</li><li>very angry → furious</li><li>very weak → feeble</li><li>very strong → powerful</li><li>very quiet → silent</li><li>very cold → freezing</li><li>very hot → boiling</li><li>very big → huge</li><li>very small → tiny</li><li>very rich → wealthy</li><li>very poor → destitute</li><li>very bright → luminous</li><li>very dark → gloomy</li><li>very fast → swift</li><li>very slow → sluggish</li><li>very clean → pristine</li><li>very dirty → filthy</li></ul></div>
{:else if t === 'm6'}
  <div><h4 class="label">Positive degree (sama)</h4>
  <p><span class="pat">as + adjective + as</span> = se-/sama. <span class="pat">not as + adjective + as</span> = tidak se-.</p>
  <p class="ex">The blue car is as fast as the red car. Peter is not as tall as Jack.</p></div>
  <div><h4 class="label">Comparative &amp; superlative</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Jenis adjective</th><th>Comparative (2 hal)</th><th>Superlative (3+ hal)</th></tr>
    <tr><td>1 suku kata, atau 2 suku kata berakhiran -y / -le / -ow</td><td><span class="pat">adj-er + than</span></td><td><span class="pat">the + adj-est</span></td></tr>
    <tr><td>2 suku kata lainnya, atau 3+ suku kata</td><td><span class="pat">more + adj + than</span></td><td><span class="pat">the most + adj</span></td></tr>
    <tr><td>Irregular</td><td>good → better<br>bad → worse<br>fun → more fun</td><td>the best<br>the worst<br>the most fun</td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Contoh perubahan kata</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Adjective</th><th>Comparative</th><th>Superlative</th></tr>
    <tr><td>happy</td><td>happier</td><td>the happiest</td></tr>
    <tr><td>ugly</td><td>uglier</td><td>the ugliest</td></tr>
    <tr><td>fast</td><td>faster</td><td>the fastest</td></tr>
    <tr><td>slow</td><td>slower</td><td>the slowest</td></tr>
    <tr><td>cool</td><td>cooler</td><td>the coolest</td></tr>
    <tr><td>hot</td><td>hotter</td><td>the hottest</td></tr>
    <tr><td>gentle</td><td>gentler</td><td>the gentlest</td></tr>
    <tr><td>simple</td><td>simpler</td><td>the simplest</td></tr>
    <tr><td>beautiful</td><td>more beautiful</td><td>the most beautiful</td></tr>
    <tr><td>interesting</td><td>more interesting</td><td>the most interesting</td></tr>
  </tbody></table></div>
  <p>Ejaan: y → ier (happier), konsonan akhir digandakan (hotter), -le cukup + r (simpler).</p></div>
  <div><h4 class="label">Double comparative (semakin…, semakin…)</h4>
  <p><span class="pat">The + comparative, the + comparative</span></p>
  <ul class="tags"><li>the faster, the better</li><li>the more, the merrier</li><li>the older, the wiser</li><li>the newer, the more expensive</li><li>the more, the better</li><li>the higher, the colder</li><li>the longer, the more expensive</li></ul></div>
  <div><h4 class="label">Idioms (juga di Meeting 10)</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><td><b>give me a hand</b></td><td>bantu aku</td><td class="ex">Could you please give me a hand to move this box?</td></tr>
    <tr><td><b>willy-nilly</b></td><td>mau gak mau / asal-asalan</td><td class="ex">They threw everything into the room willy-nilly.</td></tr>
    <tr><td><b>I didn’t mean to</b></td><td>aku tidak sengaja</td><td class="ex">Sorry, I didn’t mean to hurt your feelings.</td></tr>
    <tr><td><b>long story short</b></td><td>singkat cerita</td><td class="ex">Long story short, we ended up getting serious about one another.</td></tr>
    <tr><td><b>humble-brag</b></td><td>merendah untuk meroket</td><td class="ex">He’s humble-bragging about how tired he is from his world travels.</td></tr>
  </tbody></table></div></div>
{:else if t === 'm7'}
  <div class="cols">
    <div><h4 class="label">Meminta pendapat</h4><ul>
      <li>What are your views on …?</li><li>What is your opinion about …?</li><li>Do you think …?</li><li>What do you think about …?</li><li>How do you feel about …?</li><li>Don’t you think …?</li></ul></div>
    <div><h4 class="label">Memberi pendapat</h4><ul>
      <li>In my view, …</li><li>In my opinion, …</li><li>In my point of view, …</li><li>From my point of view, …</li></ul></div>
    <div><h4 class="label">Setuju</h4><ul>
      <li>I agree with you, because …</li><li>That’s exactly how I think/feel.</li><li>I think the same way!</li><li>You have a point there.</li></ul></div>
    <div><h4 class="label">Tidak setuju</h4><ul>
      <li>I’m afraid I disagree.</li><li>I have a completely different opinion on that.</li><li>Personally, I think the opposite, …</li><li>I disagree, I think …</li><li>I don’t think so. I think …</li><li>You’re not wrong, but I think …</li></ul></div>
  </div>
  <div><h4 class="label">Contoh dialog</h4>
  <p>A: What do you think about durian?<br>B: Durian? Oh! That’s delicious.<br>A: So, you like it?<br>B: Very much! It’s the best fruit, in my opinion.</p></div>
  <p class="note"><b>Idiom:</b> <i>agree to disagree</i> = sepakat untuk tidak berdebat lagi soal perbedaan pendapat. <span class="ex">He likes golf and his wife likes tennis, so when it comes to sports, they agree to disagree.</span></p>
{:else if t === 'm8'}
  <div><h4 class="label">Fungsi</h4><ol>
    <li>Tindakan di masa lalu yang masih relevan sekarang. <span class="ex">We have launched a new product this year.</span></li>
    <li>Tindakan yang dimulai di masa lalu dan berlanjut sampai sekarang. <span class="ex">She has worked here for five years.</span></li>
    <li>Kejadian/pencapaian baru, fokus pada hasilnya. <span class="ex">The team has completed the project.</span></li>
  </ol></div>
  <div><h4 class="label">Rumus</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th></th><th>Verbal</th><th>Nominal</th></tr>
    <tr><td>(+)</td><td><span class="pat">S + have/has + V3</span><br><span class="ex">They have signed the agreement.</span></td><td><span class="pat">S + have/has + been + ANA</span><br><span class="ex">I have been here for a long time.</span></td></tr>
    <tr><td>(−)</td><td><span class="pat">S + have/has + not + V3</span><br><span class="ex">They haven’t signed the agreement.</span></td><td><span class="pat">S + have/has + not + been + ANA</span><br><span class="ex">I haven’t been here for a long time.</span></td></tr>
    <tr><td>(?)</td><td><span class="pat">Have/Has + S + V3?</span><br><span class="ex">Have they signed the agreement?</span></td><td><span class="pat">Have/Has + S + been + ANA?</span><br><span class="ex">Have you been here for a long time?</span></td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Keterangan waktu</h4>
  <ul class="tags"><li>just</li><li>already</li><li>yet</li><li>ever</li><li>never</li><li>so far</li><li>recently</li><li>since</li><li>for</li></ul>
  <p><b>for</b> + lama waktu (for five years) · <b>since</b> + titik awal (since 2020, since I joined) · <b>yet</b> di kalimat negatif/tanya · <b>just</b> = baru saja.</p></div>
  <p class="note"><b>Ingat:</b> I/you/we/they → have, he/she/it → has. Jangan dipakai dengan waktu lampau yang spesifik: <span class="wrong">I have visited Niagara Falls last weekend.</span> → <span class="right">I visited Niagara Falls last weekend.</span></p>
  <div><h4 class="label">Contoh terjemahan</h4><ul>
    <li><i>I have visited Paris three times.</i> = Saya sudah mengunjungi Paris tiga kali.</li>
    <li><i>She has completed her report.</i> = Dia sudah menyelesaikan laporannya.</li>
    <li><i>We have never eaten sushi before.</i> = Kami belum pernah makan sushi sebelumnya.</li>
    <li><i>They have lived in this city for ten years.</i> = Mereka sudah tinggal di kota ini selama sepuluh tahun.</li>
    <li><i>He has just finished his homework.</i> = Dia baru saja menyelesaikan PR-nya.</li>
  </ul></div>
{:else if t === 'm9'}
  <div class="cols">
    <div><h4 class="label">Countable</h4><p>Bisa dihitung, punya bentuk tunggal dan jamak (biasanya + s).</p><p class="ex">chair → chairs, bottle → bottles, student → students</p></div>
    <div><h4 class="label">Uncountable</h4><p>Tidak bisa dihitung, hanya bentuk tunggal. Biasanya kata abstrak atau kumpulan.</p><p class="ex">money, furniture, information, advice, confidence, equipment, luggage</p></div>
  </div>
  <div><h4 class="label">Quantifiers</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Kata</th><th>Dipakai dengan</th><th>Contoh</th></tr>
    <tr><td>a / an</td><td>countable (tunggal)</td><td class="ex">a doctor, a pen, an apple</td></tr>
    <tr><td>many</td><td>countable</td><td class="ex">many cups, many books</td></tr>
    <tr><td>few / a few</td><td>countable</td><td class="ex">a few questions, few apples</td></tr>
    <tr><td>much</td><td>uncountable</td><td class="ex">much money, much time, much water</td></tr>
    <tr><td>little / a little</td><td>uncountable</td><td class="ex">little trouble, little patience</td></tr>
    <tr><td>some</td><td>keduanya</td><td class="ex">some tables, some bread</td></tr>
    <tr><td>any</td><td>keduanya</td><td class="ex">any forks, any advice</td></tr>
    <tr><td>no</td><td>keduanya</td><td class="ex">no magazines, no money</td></tr>
    <tr><td>a lot of</td><td>keduanya</td><td class="ex">a lot of coins, a lot of help</td></tr>
    <tr><td>plenty of</td><td>keduanya</td><td class="ex">plenty of houses, plenty of sugar</td></tr>
  </tbody></table></div></div>
  <p class="note"><b>some vs any:</b> <b>some</b> untuk kalimat positif (<i>We need some more coffee.</i>). <b>any</b> untuk kalimat negatif dan pertanyaan (<i>I didn’t have any breakfast. Have you got any sisters?</i>).</p>
{:else if t === 'm10'}
  <div><h4 class="label">1 · Modals</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Kekuatan</th><th>Modal</th><th>Contoh</th></tr>
    <tr><td>Strong (100%)</td><td>must, have to, need to</td><td class="ex">You have to tell your boss about that mistake.</td></tr>
    <tr><td>Moderate (80–90%)</td><td>had better, should</td><td class="ex">You had better write an apology letter.</td></tr>
    <tr><td>Modest (50%)</td><td>can, could, might</td><td class="ex">You can move to a new apartment.</td></tr>
  </tbody></table></div>
  <p>Modal + V1 tanpa “to”: <span class="wrong">You should to join a gym.</span> → <span class="right">You should join a gym.</span></p></div>
  <div><h4 class="label">2 · Pertanyaan</h4>
  <p><span class="pat">Why don’t you + V1?</span> <span class="ex">Why don’t you go to the doctor?</span></p>
  <p><span class="pat">How about + V-ing?</span> <span class="ex">How about bringing something your sister likes?</span></p></div>
  <div><h4 class="label">3 · Conditional type 2</h4>
  <p><span class="pat">If I were you, I would (not) + V1</span></p>
  <p class="ex">If I were you, I would tell the truth. If I were you, I would not wait for them.</p></div>
  <div><h4 class="label">4 · Recommendation &amp; suggestion</h4>
  <p><span class="pat">recommend / suggest + V-ing</span></p>
  <p class="ex">I recommend using the latest version of the browser. I suggest putting the matter to the committee.</p>
  <p><span class="wrong">I recommend to use</span> → <span class="right">I recommend using</span></p></div>
{:else if t === 'm11'}
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th></th><th>-ed</th><th>-ing</th></tr>
    <tr><td>Arti</td><td>Apa yang <b>dirasakan</b> orang</td><td>Orang/benda/situasi yang <b>menyebabkan</b> perasaan</td></tr>
    <tr><td>Contoh</td><td class="ex">I was really bored listening to the presentation.<br>He was surprised to see Helen.</td><td class="ex">That was a really boring presentation.<br>Have you seen that film? It’s really surprising.</td></tr>
  </tbody></table></div>
  <div><h4 class="label">Pola “find” ↔ “make”</h4>
  <p><span class="pat">S + find + sesuatu + -ing</span> → <span class="pat">sesuatu + makes + S + -ed</span></p>
  <p class="ex">The students find the class boring. → The class makes the students bored.<br>She finds spiders frightening. → Spiders make her frightened.</p></div>
  <div><h4 class="label">Pasangan kata</h4>
  <ul class="tags"><li>excited / exciting</li><li>bored / boring</li><li>interested / interesting</li><li>amazed / amazing</li><li>amused / amusing</li><li>confused / confusing</li><li>depressed / depressing</li><li>embarrassed / embarrassing</li><li>exhausted / exhausting</li><li>frightened / frightening</li><li>annoyed / annoying</li><li>fascinated / fascinating</li><li>overwhelmed / overwhelming</li><li>frustrated / frustrating</li><li>tired / tiring</li></ul></div>
{:else if t === 'm12'}
  <div class="tablewrap"><table class="f"><tbody>
    <tr><td><b>side hustle</b> (n)</td><td>Pekerjaan tambahan di samping pekerjaan utama untuk mendapat penghasilan tambahan.</td></tr>
    <tr><td><b>moonlighting</b> (n)</td><td>Bekerja di pekerjaan kedua <b>secara diam-diam</b>, tanpa memberi tahu kantor utama.</td></tr>
  </tbody></table></div>
  <div><h4 class="label">Latihan bicara</h4><ul>
    <li>In your opinion, how important is having side hustles? Why?</li>
    <li>What do you need to think about before having side hustles?</li>
    <li>Is moonlighting common in Indonesia?</li>
    <li>Do you think “hustle culture” is a positive or negative concept? Why?</li>
  </ul>
  <p class="ex">Contoh jawaban: In my opinion, side hustles are important because they give us extra income. But I think we should manage our time well so we don’t feel exhausted.</p></div>
  <p class="note"><b>Review -ed/-ing:</b> That was an embarrassing mistake. I’m worried about the test. The teacher was pleased with our progress. It was shocking to hear the news.</p>
{:else if t === 'm13'}
  <div><h4 class="label">Tabel pronoun</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Subject</th><th>Object</th><th>Possessive adj.</th><th>Possessive pronoun</th><th>Reflexive</th></tr>
    <tr><td>I</td><td>me</td><td>my</td><td>mine</td><td>myself</td></tr>
    <tr><td>you</td><td>you</td><td>your</td><td>yours</td><td>yourself</td></tr>
    <tr><td>he</td><td>him</td><td>his</td><td>his</td><td>himself</td></tr>
    <tr><td>she</td><td>her</td><td>her</td><td>hers</td><td>herself</td></tr>
    <tr><td>it</td><td>it</td><td>its</td><td>—</td><td>itself</td></tr>
    <tr><td>we</td><td>us</td><td>our</td><td>ours</td><td>ourselves</td></tr>
    <tr><td>they</td><td>them</td><td>their</td><td>theirs</td><td>themselves</td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Aturan</h4><ul>
    <li><b>Subject</b> pronoun untuk subjek: <span class="wrong">Me and Sarah went</span> → <span class="right">Sarah and I went</span></li>
    <li><b>Object</b> pronoun setelah kata kerja/preposisi: <span class="wrong">gave John and I</span> → <span class="right">gave John and me</span></li>
    <li><b>Possessive pronoun</b> tanpa apostrof dan tanpa noun sesudahnya: <span class="wrong">your’s, ours one</span> → <span class="right">yours, ours</span></li>
    <li><span class="wrong">theirselves</span> → <span class="right">themselves</span></li>
  </ul></div>
  <div><h4 class="label">Spot the mistakes</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Salah</th><th>Benar</th><th>Alasan</th></tr>
    <tr><td class="wrong">She’s married with a dentist.</td><td class="right">She’s married to a dentist.</td><td>married to</td></tr>
    <tr><td class="wrong">She was boring in the class.</td><td class="right">She was bored in the class.</td><td>-ed = perasaan</td></tr>
    <tr><td class="wrong">I have visited Niagara Falls last weekend.</td><td class="right">I visited Niagara Falls last weekend.</td><td>last → Simple Past</td></tr>
    <tr><td class="wrong">The women who works here is from Japan.</td><td class="right">The woman who works here is from Japan.</td><td>tunggal: woman, is</td></tr>
    <tr><td class="wrong">I must to call him.</td><td class="right">I must call him.</td><td>modal + V1</td></tr>
    <tr><td class="wrong">I like very much ice cream.</td><td class="right">I like ice cream very much.</td><td>very much di akhir</td></tr>
    <tr><td class="wrong">She can to drive.</td><td class="right">She can drive.</td><td>modal + V1</td></tr>
    <tr><td class="wrong">Every students like the teacher.</td><td class="right">Every student likes the teacher.</td><td>every + tunggal</td></tr>
    <tr><td class="wrong">I enjoyed from the movie.</td><td class="right">I enjoyed the movie.</td><td>enjoy + objek langsung</td></tr>
    <tr><td class="wrong">Where I can find a bank?</td><td class="right">Where can I find a bank?</td><td>modal sebelum subjek</td></tr>
    <tr><td class="wrong">You speak English good.</td><td class="right">You speak English very well.</td><td>adverb: well</td></tr>
    <tr><td class="wrong">The house isn’t enough big.</td><td class="right">The house isn’t big enough.</td><td>adjective + enough</td></tr>
    <tr><td class="wrong">I live in United States.</td><td class="right">I live in the United States.</td><td>the + United States</td></tr>
    <tr><td class="wrong">She doesn’t listen me.</td><td class="right">She doesn’t listen to me.</td><td>listen to</td></tr>
    <tr><td class="wrong">You should not to smoke.</td><td class="right">You should not smoke.</td><td>should + V1</td></tr>
  </tbody></table></div></div>
{:else if t === 'm14'}
  <p>Relative pronoun menghubungkan dua klausa dan memberi informasi tambahan tentang sebuah noun.</p>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Pronoun</th><th>Untuk</th><th>Contoh</th></tr>
    <tr><td><b>who</b></td><td>orang (subjek)</td><td class="ex">The woman who called earlier is my boss.</td></tr>
    <tr><td><b>whom</b></td><td>orang (objek)</td><td class="ex">The man whom I spoke to is the CEO.</td></tr>
    <tr><td><b>which</b></td><td>benda / hewan</td><td class="ex">The laptop which I bought last week is very fast.</td></tr>
    <tr><td><b>that</b></td><td>orang atau benda</td><td class="ex">Is there a song that always cheers you up?</td></tr>
    <tr><td><b>whose</b></td><td>kepemilikan</td><td class="ex">This is the engineer whose design won an award.</td></tr>
  </tbody></table></div>
  <div><h4 class="label">Menggabungkan kalimat</h4><ol>
    <li>Cari noun dan pronoun yang merujuk ke hal yang sama.</li>
    <li>Ganti pronoun-nya dengan relative pronoun yang cocok.</li>
    <li>Letakkan klausanya tepat setelah noun tersebut, dan jangan tulis pronoun lama lagi.</li>
  </ol>
  <ul>
    <li>The girl is my colleague. <i>She</i> speaks five languages. → <span class="right">The girl <b>who</b> speaks five languages is my colleague.</span></li>
    <li>That’s the man. <i>His</i> car was stolen. → <span class="right">That’s the man <b>whose</b> car was stolen.</span></li>
    <li>The woman is my aunt. You met <i>her</i> at the party. → <span class="right">The woman <b>whom</b> you met at the party is my aunt.</span></li>
    <li>I read the book. You recommended <i>it</i>. → <span class="right">I read the book <b>which</b> you recommended.</span> (<span class="wrong">… recommended it</span>)</li>
  </ul></div>
{:else if t === 'm15'}
  <div><h4 class="label">Idioms</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><td><b>social climber</b></td><td>orang yang memanfaatkan pertemanan untuk menaikkan status sosial</td><td class="ex">He is a social climber who only makes friends with famous people.</td></tr>
    <tr><td><b>break the internet</b></td><td>sangat viral, semua orang membicarakannya</td><td class="ex">The celebrity’s new video broke the internet.</td></tr>
    <tr><td><b>to stalk</b></td><td>mencari tahu secara mendalam tentang seseorang/sesuatu</td><td class="ex">I sometimes look through my favorite celebrities’ Instagram profiles.</td></tr>
  </tbody></table></div></div>
  <div class="cols">
    <div><h4 class="label">Sisi positif</h4><ul><li>Komunikasi dan tetap terhubung</li><li>Belajar skill baru</li><li>Promosi bisnis</li><li>Mencari lowongan kerja (LinkedIn)</li></ul></div>
    <div><h4 class="label">Sisi negatif</h4><ul><li>Membuang waktu</li><li>Bikin kecanduan</li><li>Menyebarkan hoaks</li><li>Risiko data pribadi</li></ul></div>
  </div>
  <div><h4 class="label">Contoh pertanyaan</h4><ul>
    <li>Have you ever bought something because you saw it on Instagram or TikTok?</li>
    <li>Do you think social media is more useful for entertainment or education? Why?</li>
    <li>If you were a content creator, what kind of content would you make?</li>
  </ul></div>
{:else if t === 'm16'}
  <div><h4 class="label">Vocabulary</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Kata</th><th>Arti</th><th>Contoh</th></tr>
    <tr><td><b>goal</b></td><td>tujuan</td><td class="ex">Setting a clear goal helps me stay focused.</td></tr>
    <tr><td><b>habit</b></td><td>kebiasaan</td><td class="ex">Waking up early is a good habit.</td></tr>
    <tr><td><b>motivation</b></td><td>motivasi, semangat</td><td class="ex">I need strong motivation to keep working toward my goals.</td></tr>
    <tr><td><b>commitment</b></td><td>komitmen</td><td class="ex">Making a commitment means taking action every day.</td></tr>
    <tr><td><b>manage</b></td><td>mengatur</td><td class="ex">I need to manage my time effectively.</td></tr>
    <tr><td><b>achieve</b></td><td>mencapai</td><td class="ex">What goal do you want to achieve this year?</td></tr>
    <tr><td><b>prioritize</b></td><td>memprioritaskan</td><td class="ex">I plan to prioritize my health this year.</td></tr>
    <tr><td><b>realistic</b></td><td>realistis</td><td class="ex">Set realistic goals that you can actually accomplish.</td></tr>
    <tr><td><b>deadline</b></td><td>batas waktu</td><td class="ex">I have to finish this project before the deadline.</td></tr>
    <tr><td><b>progress</b></td><td>kemajuan</td><td class="ex">I can see my progress because I have completed three tasks.</td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Membicarakan resolusi</h4>
  <p><span class="pat">I will + V1</span> · <span class="pat">I’m going to + V1</span> · <span class="pat">I want to + V1</span></p>
  <p class="ex">I will manage my time better. I will improve my presentation skills. I’m starting a new hobby this month. I want to stop staying up too late and get enough sleep.</p></div>
{:else if t === 'm17'}
  <p>Review sebelum final exam: tenses (M2–M5, M8), alternatives to “very” (M5), adjectives -ed/-ing (M11), dan relative pronouns (M14). Trivia quiz ada di <b>M17 · Business English Trivia</b>. Tiap bagian diberi <b>analogi</b> sederhana supaya gampang diingat.</p>

  <div><h4 class="label">Kisi-kisi final exam</h4>
  <p>Soal final exam akan mirip latihan di slide M17 (kunci jawabannya ada di tombol slide berjawaban di bawah):</p>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Bagian</th><th>Bentuk soal</th><th>Contoh</th></tr>
    <tr><td>1 · Tenses (20 soal)</td><td>Pilih satu dari dua bentuk kata kerja</td><td class="ex">Mom goes/went to the airport yesterday.</td></tr>
    <tr><td>2 · Alternatives to “very”</td><td>Hafalkan 18 pasang kata</td><td class="ex">very cold → freezing</td></tr>
    <tr><td>3 · -ed / -ing (10 soal)</td><td>Pilih satu dari dua adjective</td><td class="ex">The movie was so bored/boring that I almost fell asleep.</td></tr>
    <tr><td>4 · Relative pronouns (10 soal)</td><td>Isi dengan who, whose, which, atau that</td><td class="ex">The woman ___ car was stolen reported it to the police.</td></tr>
  </tbody></table></div>
  <p>Walaupun tidak tertulis di daftar materi, soal tenses juga memuat <b>Present Perfect</b> (<i>has visited, have finished, have seen, has worked</i>).</p></div>

  <div><h4 class="label">1 · Tenses: lihat “rambu waktu” dulu</h4>
  <p class="note"><b>Analogi</b>Keterangan waktu (yesterday, now, tomorrow…) itu seperti <b>rambu jalan</b>. Sebelum menyetir, kamu lihat rambunya dulu, baru pilih jalur. Di soal tenses juga begitu: cari kata waktunya dulu, jangan langsung menebak kata kerjanya.</p>
  <div class="cols">
    <div><b>Simple Present = jadwal tetap</b>
      <p>Seperti <b>jadwal kereta</b> atau alarm yang bunyi tiap pagi: kegiatan rutin yang selalu sama.</p>
      <p><span class="pat">S + V1(s/es)</span></p>
      <ul class="tags"><li>every day</li><li>usually</li><li>always</li><li>every morning</li></ul>
      <p class="ex">I eat breakfast at 7 a.m. every day.</p>
      <p>He/she/it (satu orang/benda) → V1 + s/es: <i>she works</i>. I/you/we/they → V1 polos: <i>the students practice</i>.</p></div>
    <div><b>Simple Past = foto di album</b>
      <p>Seperti <b>foto lama</b> di album: kejadiannya sudah selesai dan jelas kapan terjadinya.</p>
      <p><span class="pat">S + V2</span></p>
      <ul class="tags"><li>yesterday</li><li>last night/weekend</li><li>two days ago</li></ul>
      <p class="ex">Mom went to the airport yesterday.</p>
      <p><i>Did/didn’t</i> sudah membawa “cap masa lalu”, jadi kata kerjanya kembali ke V1. Satu kalimat cukup satu cap: <span class="wrong">didn’t went</span> → <span class="right">didn’t go</span>.</p></div>
    <div><b>Present Continuous = siaran langsung</b>
      <p>Seperti <b>live streaming</b>: kejadiannya sedang berlangsung saat kamu bicara.</p>
      <p><span class="pat">S + am/is/are + V-ing</span></p>
      <ul class="tags"><li>now</li><li>right now</li><li>at the moment</li><li>Look!</li></ul>
      <p class="ex">They are writing letters at the moment.</p>
      <p><i>am/is/are</i> dan <i>-ing</i> itu <b>sepasang sepatu</b>, harus dipakai dua-duanya: <span class="wrong">She writing</span> / <span class="wrong">He is type</span> → <span class="right">She is writing</span> / <span class="right">He is typing</span>.</p></div>
    <div><b>Simple Future = catatan di kalender</b>
      <p>Seperti menulis <b>janji di kalender</b> untuk hari yang belum datang.</p>
      <p><span class="pat">S + will + V1</span></p>
      <ul class="tags"><li>tomorrow</li><li>next week/month</li><li>later</li></ul>
      <p class="ex">We will go to Bali next month.</p>
      <p>Setelah <i>will</i>, kata kerja selalu polos untuk semua subjek: <span class="wrong">she will buys</span> → <span class="right">she will buy</span>.</p></div>
    <div><b>Present Perfect = centang di to-do list</b>
      <p>Seperti <b>tanda centang ✓</b> di to-do list atau stempel di paspor: yang penting <b>hasilnya sudah ada sekarang</b>, bukan kapan persisnya.</p>
      <p><span class="pat">S + have/has + V3</span></p>
      <ul class="tags"><li>already</li><li>just</li><li>many times</li><li>ever / never</li><li>since</li><li>for</li></ul>
      <p class="ex">I have seen that movie already.</p>
      <p>I/you/we/they → <b>have</b>, he/she/it → <b>has</b>.</p></div>
  </div></div>

  <div><h4 class="label">Jebakan favorit: Present Perfect vs Simple Past</h4>
  <p class="note"><b>Analogi</b>Simple Past itu <b>foto yang ada tanggalnya</b> di belakang (kapan-nya jelas). Present Perfect itu <b>piala di lemari</b>: orang tahu kamu pernah menang, tapi tanggalnya tidak disebut. Begitu kalimat menyebut waktu lampau yang jelas (yesterday, last night, in 2020), pakai Simple Past.</p>
  <ul>
    <li><span class="wrong">She has finished her homework last night.</span> → <span class="right">She finished her homework last night.</span></li>
    <li><span class="right">He has visited Paris many times.</span> (berapa kali, bukan kapan → Present Perfect)</li>
    <li><span class="right">She has worked here since 2018.</span> (mulai 2018 dan sampai sekarang masih bekerja)</li>
  </ul>
  <p><b>since</b> = titik mulai, seperti tanggal di karcis masuk (<i>since 2018, since Monday</i>). <b>for</b> = lamanya, seperti angka di stopwatch (<i>for five years, for two hours</i>).</p></div>

  <div><h4 class="label">Cara mengerjakan soal tenses (4 langkah)</h4>
  <p>Contoh: <i>He ___ Paris many times.</i></p>
  <ol>
    <li><b>Cari rambu waktunya</b> → <i>many times</i></li>
    <li><b>Tentukan tense-nya</b> → pengalaman sampai sekarang = Present Perfect</li>
    <li><b>Cek subjeknya</b> → <i>He</i> → pakai <i>has</i></li>
    <li><b>Ubah kata kerjanya</b> → visit → visited (V3)</li>
  </ol>
  <p>Jawaban: <span class="right">He has visited Paris many times.</span></p></div>

  <div><h4 class="label">2 · Alternatives to “very”: versi naik level</h4>
  <p class="note"><b>Analogi</b><i>very + kata biasa</i> itu seperti <b>menambah gula satu sendok lagi</b>. Kata penggantinya sudah langsung <b>versi paling manis</b>: lebih singkat dan terdengar lebih natural.</p>
  <ul class="tags"><li>very happy → thrilled</li><li>very sad → heartbroken</li><li>very angry → furious</li><li>very weak → feeble</li><li>very strong → powerful</li><li>very quiet → silent</li><li>very cold → freezing</li><li>very hot → boiling</li><li>very big → huge</li><li>very small → tiny</li><li>very rich → wealthy</li><li>very poor → destitute</li><li>very bright → luminous</li><li>very dark → gloomy</li><li>very fast → swift</li><li>very slow → sluggish</li><li>very clean → pristine</li><li>very dirty → filthy</li></ul>
  <p class="ex">It’s very cold today. → It’s freezing today.</p>
  <p>Karena sudah “level maksimal”, jangan ditambah <i>very</i> lagi: <span class="wrong">very freezing</span> → <span class="right">freezing</span> (kalau mau menegaskan: <i>absolutely freezing</i>).</p></div>

  <div><h4 class="label">3 · -ed atau -ing: penerima atau pengirim?</h4>
  <p class="note"><b>Analogi</b>Bayangkan perasaan itu <b>paket kiriman</b>. Yang <b>-ing</b> adalah <b>pengirimnya</b> (film, berita, rapat), yang <b>-ed</b> adalah <b>penerimanya</b> (orang yang merasakan). Film yang <i>boring</i> mengirim rasa bosan, penontonnya yang jadi <i>bored</i>.</p>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th></th><th>-ing (pengirim)</th><th>-ed (penerima)</th></tr>
    <tr><td>Siapa</td><td>Benda/situasi/orang yang <b>menyebabkan</b> perasaan</td><td>Orang yang <b>merasakan</b></td></tr>
    <tr><td>Tanyakan</td><td>“Apa yang bikin?”</td><td>“Siapa yang merasa?”</td></tr>
    <tr><td>Contoh</td><td class="ex">The match was exciting.<br>The news was shocking.<br>The long meeting was exhausting.</td><td class="ex">I was excited about my trip.<br>She felt embarrassed.<br>We were amazed by the scenery.</td></tr>
  </tbody></table></div>
  <ul>
    <li>Setelah <i>feel/felt</i> hampir selalu -ed: <i>felt confused, felt embarrassed</i>.</li>
    <li>Pola <i>be + -ed + preposisi</i>: <i>frightened of, disappointed with, excited about</i>.</li>
    <li>Hati-hati: <i>I am boring</i> = aku orangnya membosankan (aku yang bikin orang lain bosan). <i>I am bored</i> = aku merasa bosan. Beda dua huruf, beda arti!</li>
  </ul></div>

  <div><h4 class="label">4 · Relative pronouns: kata “yang” versi Inggris</h4>
  <p class="note"><b>Analogi</b>Relative pronoun itu <b>lem</b> yang menempelkan dua kalimat jadi satu, sama seperti kata <b>“yang”</b> dalam bahasa Indonesia. Bedanya, bahasa Inggris punya beberapa “yang”, tergantung apa yang dibicarakan.</p>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Pronoun</th><th>Arti</th><th>Untuk</th><th>Contoh</th></tr>
    <tr><td><b>who</b></td><td>yang (orang)</td><td>orang sebagai pelaku</td><td class="ex">The teacher who teaches English is very friendly.</td></tr>
    <tr><td><b>whom</b></td><td>yang (orang)</td><td>orang yang dikenai tindakan</td><td class="ex">The man whom I spoke to is the CEO.</td></tr>
    <tr><td><b>which</b></td><td>yang (benda)</td><td>benda, hewan, tempat</td><td class="ex">The restaurant which we visited last weekend was excellent.</td></tr>
    <tr><td><b>that</b></td><td>yang (serbaguna)</td><td>orang atau benda, seperti kunci serep</td><td class="ex">The movie that we watched last night was really interesting.</td></tr>
    <tr><td><b>whose</b></td><td>yang …-nya</td><td>kepemilikan, selalu + kata benda</td><td class="ex">The woman whose car was stolen reported it to the police.<br>= Wanita yang <b>mobilnya</b> dicuri…</td></tr>
  </tbody></table></div>
  <ol>
    <li><b>Lihat kata sebelum titik-titik:</b> orang → <i>who</i>, benda/tempat → <i>which</i>.</li>
    <li><b>Lihat kata sesudahnya:</b> kalau langsung kata benda (<i>car, roof, assignment</i>) dan bisa diartikan “-nya”, jawabannya <i>whose</i>, untuk orang maupun benda: <i>The house whose roof was damaged</i> = rumah yang atapnya rusak.</li>
    <li><b>who vs whom:</b> <i>who</i> diikuti kata kerja (<i>who teaches, who won</i>). <i>whom</i> diikuti subjek baru (<i>whom I spoke to</i>).</li>
  </ol>
  <p class="note"><b>Tips ujian</b>Di soal isian, <i>that</i> boleh menggantikan <i>who</i> atau <i>which</i>, seperti kunci serep. Tapi <i>that</i> <b>tidak bisa</b> menggantikan <i>whose</i>: <span class="wrong">The woman that car was stolen</span> → <span class="right">The woman whose car was stolen</span>.</p></div>

  <div><h4 class="label">Contekan cepat saat ujian</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Kalau soalnya…</th><th>Tanyakan dulu</th></tr>
    <tr><td>Titik-titik di kata kerja</td><td>Rambu waktunya apa? → pilih tense → cek subjek</td></tr>
    <tr><td>Pilihan pasangan -ed / -ing</td><td>Pengirim (-ing) atau penerima (-ed) perasaan?</td></tr>
    <tr><td>Pilihan who / which / whose</td><td>Sebelumnya orang atau benda? Sesudahnya langsung kata benda (“-nya”)?</td></tr>
    <tr><td>Ada “very + kata”</td><td>Ada satu kata yang lebih kuat? (very cold → freezing)</td></tr>
  </tbody></table></div></div>
{:else if t === 'm17t'}
  <p>Trivia quiz dari Meeting 17: tiga ronde, yaitu singkatan, kosakata bisnis, dan idiom.</p>
  <div><h4 class="label">Round 1 · Abbreviations</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><td><b>ASAP</b></td><td>as soon as possible</td><td><b>CEO</b></td><td>Chief Executive Officer</td></tr>
    <tr><td><b>FYI</b></td><td>for your information</td><td><b>ETA</b></td><td>Estimated Time of Arrival</td></tr>
    <tr><td><b>BTW</b></td><td>by the way</td><td><b>DOB</b></td><td>date of birth</td></tr>
    <tr><td><b>DIY</b></td><td>do it yourself</td><td><b>KPI</b></td><td>Key Performance Indicator</td></tr>
    <tr><td><b>AKA</b></td><td>also known as</td><td><b>FAQ</b></td><td>frequently asked questions</td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Round 2 · Business vocabulary</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Kata</th><th>Arti</th></tr>
    <tr><td><b>call off</b> (a meeting)</td><td>membatalkan (cancel)</td></tr>
    <tr><td><b>wrap up</b> (a project)</td><td>menyelesaikan (finish)</td></tr>
    <tr><td><b>lay off</b> (employees)</td><td>memberhentikan karyawan, PHK</td></tr>
    <tr><td><b>benchmark</b></td><td>standar/patokan untuk membandingkan</td></tr>
    <tr><td><b>brainstorming</b></td><td>mengumpulkan ide bersama-sama</td></tr>
    <tr><td><b>blue-collar</b></td><td>pekerja kasar/lapangan (manual labor)</td></tr>
    <tr><td><b>white-collar</b></td><td>pekerja kantoran (office workers)</td></tr>
    <tr><td><b>start-up</b></td><td>bisnis baru yang tumbuh cepat</td></tr>
    <tr><td><b>burnout</b></td><td>kelelahan karena kerja berlebihan atau stres</td></tr>
    <tr><td><b>break-even</b></td><td>balik modal: tidak untung, tidak rugi</td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Round 3 · Business idioms</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><td><b>think outside the box</b></td><td>berpikir kreatif</td></tr>
    <tr><td><b>a piece of cake</b></td><td>sangat mudah</td></tr>
    <tr><td><b>break the ice</b></td><td>mencairkan suasana</td></tr>
    <tr><td><b>low-hanging fruit</b></td><td>pekerjaan/peluang yang mudah diraih</td></tr>
    <tr><td><b>go the extra mile</b></td><td>berusaha lebih dari yang diharapkan</td></tr>
  </tbody></table></div></div>
{:else if t === 'sp'}
  <p>Tes berlangsung <b>3–4 menit per orang</b>. Pilih satu nomor (01–06, tidak boleh sama dengan teman), lalu jawab pertanyaan dari topik itu dengan jelas. Kalau belum paham pertanyaannya, boleh minta klarifikasi.</p>
  <p class="note"><b>Rumus jawaban:</b> jawab → alasan (<i>because…</i>) → contoh/detail (<i>For example…</i>). Cukup 2–4 kalimat, jangan hanya satu kata.</p>
  <div><h4 class="label">Pola jawaban</h4>
  <div class="tablewrap"><table class="f"><tbody>
    <tr><th>Pertanyaan</th><th>Pola</th><th>Contoh</th></tr>
    <tr><td>How often…?</td><td><span class="pat">adverb of frequency + V1</span> (M2)</td><td class="ex">I use it every day, usually in the evening.</td></tr>
    <tr><td>Do you prefer A or B?</td><td><span class="pat">I prefer + V-ing/noun + because…</span></td><td class="ex">I prefer meeting in person because it feels more personal.</td></tr>
    <tr><td>Would you rather A or B?</td><td><span class="pat">I’d rather + V1 + because…</span></td><td class="ex">I’d rather work from home because I can save time.</td></tr>
    <tr><td>Have you ever…?</td><td><span class="pat">Yes, I have / No, I haven’t + V2</span> (M8, M3)</td><td class="ex">Yes, I have. I took a break last year.</td></tr>
    <tr><td>What’s the best… you’ve ever…?</td><td><span class="pat">The best… I’ve ever… was…</span> (M6, M8)</td><td class="ex">The best trip I’ve ever had was to Bali.</td></tr>
    <tr><td>Plans / next year</td><td><span class="pat">I’m going to / I’d like to + V1</span> (M4)</td><td class="ex">I’m going to take an online course.</td></tr>
    <tr><td>Health advice</td><td><span class="pat">You should + V1</span> (M10)</td><td class="ex">You should exercise regularly.</td></tr>
    <tr><td>Should…? / opini</td><td><span class="pat">In my opinion, / I think… because…</span> (M7)</td><td class="ex">In my opinion, they shouldn’t, because it can be addictive.</td></tr>
    <tr><td>Tidak paham</td><td colspan="2" class="ex">Sorry, could you repeat the question, please? / What do you mean by…?</td></tr>
  </tbody></table></div></div>
  <div><h4 class="label">Topik dan pertanyaan</h4>
  <div class="cols">
    <div><b>Social Media</b><ol><li>How often do you use social media?</li><li>What do you like and dislike about social media?</li><li>Would you rather share your daily life on Instagram or keep it private? Why?</li><li>Do you prefer chatting with friends through social media or meeting in person? Why?</li><li>Should children be allowed to use social media? Why or why not?</li><li>Have you ever taken a break from social media? Why or why not?</li></ol></div>
    <div><b>Health and Lifestyle</b><ol><li>What do you do to stay healthy?</li><li>How do you manage stress?</li><li>Do you prefer cooking at home or eating out? Why?</li><li>Would you rather give up sugar or give up caffeine? Why?</li><li>What health advice would you give to someone who wants to be fit?</li><li>How do you balance work and health?</li></ol></div>
    <div><b>Travel and Culture</b><ol><li>What’s the best trip you’ve ever had?</li><li>What country would you like to visit and why?</li><li>What are some cultural traditions in your country?</li><li>Would you rather travel to a new country every year or visit your favorite country many times? Why?</li><li>Would you rather travel with a detailed plan or go with the flow? Why?</li><li>Do you prefer historical places or modern cities? Why?</li></ol></div>
    <div><b>Work and Business</b><ol><li>Would you rather work from home or in an office? Why?</li><li>Would you rather have a high-paying job you dislike or a lower-paying job you love? Why?</li><li>Would you rather run your own business or work for a big company? Why?</li><li>What skills are important in the workplace today?</li><li>What are the advantages of working from the office?</li><li>What are the challenges of starting your own business?</li></ol></div>
    <div><b>Daily Life</b><ol><li>What’s something you wish you had more time for?</li><li>What do you usually do after work?</li><li>How do you usually spend your weekends?</li><li>Do you prefer shopping online or at physical stores? Why?</li><li>Do you prefer planning your day or being spontaneous? Why?</li><li>Would you rather have a super busy morning or a super busy evening? Why?</li></ol></div>
    <div><b>Future Plans</b><ol><li>What are your plans for the next six months?</li><li>What would you like to achieve by the end of this month?</li><li>Is there anything new you would like to try next year? What’s that?</li><li>Which country would you like to visit in the next few years?</li><li>What is one habit you would like to change?</li><li>What activity do you want to try at least once in your life?</li></ol></div>
  </div></div>
{/if}
