# -*- coding: utf-8 -*-
"""privacy.html ve terms.html dosyalarına EN/TR dışındaki dilleri ekler.
Çalıştır: python3 tool/legal_i18n.py   (repo kökünden)"""
import re, pathlib, json

E = '<a href="mailto:csknrmk.aydn@icloud.com">csknrmk.aydn@icloud.com</a>'
def G(hl): return f'<a href="https://policies.google.com/privacy?hl={hl}">'

LANGS = {  # kod: (sekme adı, marka, yön)
 'de': ('Deutsch', 'Locker', 'ltr'), 'es': ('Español', 'Suelta', 'ltr'), 'fr': ('Français', 'Desserre', 'ltr'),
 'pt': ('Português', 'Relaxa', 'ltr'), 'it': ('Italiano', 'Molla', 'ltr'), 'ja': ('日本語', 'ゆるあご', 'ltr'),
 'ko': ('한국어', '턱풀기', 'ltr'), 'zh': ('繁體中文', '鬆口氣', 'ltr'), 'hi': ('हिन्दी', 'आराम', 'ltr'), 'ar': ('العربية', 'استرخِ', 'rtl'),
}

# ---------------- GİZLİLİK ----------------
P = {}
P['de'] = dict(title='Datenschutzerklärung', meta='{b} (auch als Teeth Apart, Farkında und unter weiteren lokalen Namen veröffentlicht) · Gültig ab 7. Dezember 2026',
 box='<strong>Kurz gesagt:</strong> Die App hat keine Konten, keine Server, keine Werbung und keine Analyse-Tools. Alles, was du eingibst, bleibt auf deinem Handy.',
 s=[('1. Wer wir sind', [f'Die App wird von Aydın Coşkunırmak entwickelt, einem unabhängigen Entwickler aus İstanbul, Türkei („wir“). Kontakt: {E}.']),
 ('2. Was die App speichert', ['Wenn du die App nutzt, wird Folgendes <strong>nur auf deinem Gerät</strong> gespeichert:', ['deine Check-in-Antworten (z. B. „Zähne locker“ oder „ich presse“, Hände, Haltung, Wasser) und die Uhrzeit jedes Check-ins;', 'die Situation, die du optional auswählst (Arbeit, Meeting, Handy, Autofahren, Pause);', 'deine Einstellungen (Sprache, erfasste Gewohnheiten, Anzahl und Optionen der Erinnerungen).'], 'Diese Daten erreichen uns nie. Sie werden weder an uns noch an einen von uns betriebenen Server gesendet, denn wir betreiben keine Server. Check-ins, die älter als 90 Tage sind, werden automatisch gelöscht.']),
 ('3. Benachrichtigungen', ['Erinnerungen werden vom Betriebssystem deines Handys lokal geplant. Es gibt keinen Push-Dienst und keinen Server. Du kannst Benachrichtigungen jederzeit in der App oder in den Einstellungen deines Handys ausschalten.']),
 ('4. Was wir nicht tun', [['Wir verlangen kein Konto und erheben weder Name, E-Mail, Telefonnummer noch Standort.', 'Wir nutzen keine Werbe-, Analyse-, Absturzbericht- oder Tracking-SDKs.', 'Wir verkaufen, vermieten oder teilen deine Daten nicht, denn wir haben sie nicht.']]),
 ('5. Dienste von Google', [['<strong>Google Play</strong> liefert die App und ihre Updates. Wenn du über das In-App-Bewertungsfenster bewertest, wird das von Google Play abgewickelt.', '<strong>Abonnements</strong> (falls angeboten) werden über Google Play Billing gekauft und verwaltet. Zahlungsdaten verarbeitet Google; wir erhalten nur die Bestätigung, dass ein Abo aktiv ist.', '<strong>Android-Sicherung:</strong> Wenn du die Gerätesicherung aktiviert hast, kann Android die lokalen Daten der App in die Sicherung in deinem eigenen Google-Konto aufnehmen. Das steuerst du bzw. Google, nicht wir.'], f'Für die Verarbeitung durch Google gilt die {G("de")}Datenschutzerklärung von Google</a>.']),
 ('6. Teilen und Export', ['Die App teilt nur etwas, wenn du es möchtest, z. B. die Nachricht „Mit Freunden teilen“, den CSV-Export oder Feedback, das du sendest. Dafür werden das Teilen-Menü oder die Zwischenablage deines Handys genutzt; du entscheidest, wohin die Inhalte gehen.']),
 ('7. Daten löschen', ['Du kannst alle gespeicherten Check-ins unter <em>Einstellungen → Alle Daten löschen</em> entfernen. Beim Deinstallieren der App wird alles gelöscht, was sie auf deinem Gerät gespeichert hat.']),
 ('8. Gesundheitsbezogene Angaben', ['Antworten zu Zähnepressen, Nägelkauen oder Haltung können sich auf deine Gesundheit beziehen. Sie werden nur auf deinem Gerät gespeichert und nie an uns übertragen. Die App ist ein Achtsamkeits-Tool und kein Medizinprodukt; sie diagnostiziert oder behandelt keine Erkrankungen.']),
 ('9. Kinder', ['Die App richtet sich nicht an Kinder unter 13 Jahren, und wir erheben wissentlich keine Daten von ihnen.']),
 ('10. Deine Rechte', [f'Nach der DSGVO und anderen Datenschutzgesetzen hast du das Recht auf Auskunft, Berichtigung und Löschung deiner personenbezogenen Daten. Da wir keine deiner Daten speichern, kannst du diese Rechte direkt in der App ausüben. Bei Fragen schreib uns an die oben genannte Adresse.']),
 ('11. Änderungen', ['Wenn sich diese Erklärung ändert, aktualisieren wir diese Seite und das obige Datum. Wesentliche Änderungen werden auch in den Update-Hinweisen der App erwähnt.'])])

P['es'] = dict(title='Política de privacidad', meta='{b} (también publicada como Teeth Apart, Farkında y otros nombres locales) · Vigente desde el 7 de diciembre de 2026',
 box='<strong>En resumen:</strong> la app no tiene cuentas, servidores, anuncios ni herramientas de análisis. Todo lo que introduces se queda en tu teléfono.',
 s=[('1. Quiénes somos', [f'La app la desarrolla Aydın Coşkunırmak, desarrollador independiente con sede en Estambul, Turquía («nosotros»). Contacto: {E}.']),
 ('2. Qué guarda la app', ['Cuando usas la app, se guarda lo siguiente <strong>solo en tu dispositivo</strong>:', ['tus respuestas de registro (por ejemplo «dientes separados» o «apretando», manos, postura, agua) y la hora de cada registro;', 'la situación que elijas opcionalmente (trabajando, reunión, móvil, conduciendo, descansando);', 'tus ajustes (idioma, hábitos seguidos, número y opciones de recordatorios).'], 'Nunca recibimos esta información. No se envía a nosotros ni a ningún servidor nuestro, porque no tenemos servidores. Los registros de más de 90 días se eliminan automáticamente.']),
 ('3. Notificaciones', ['Los recordatorios los programa localmente el sistema operativo de tu teléfono. No intervienen servicios push ni servidores remotos. Puedes desactivar las notificaciones en cualquier momento desde la app o los ajustes del teléfono.']),
 ('4. Lo que no hacemos', [['No te pedimos crear una cuenta ni recopilamos tu nombre, correo, número de teléfono o ubicación.', 'No usamos SDK de publicidad, análisis, informes de errores ni seguimiento.', 'No vendemos, alquilamos ni compartimos tus datos, porque no los tenemos.']]),
 ('5. Servicios de Google', [['<strong>Google Play</strong> distribuye la app y sus actualizaciones. Si valoras la app desde la ventana de reseña integrada, lo gestiona Google Play.', 'Las <strong>suscripciones</strong> (si se ofrecen) se compran y gestionan con Google Play Billing. Google procesa los datos de pago; nosotros solo recibimos la confirmación de que la suscripción está activa.', '<strong>Copia de seguridad de Android:</strong> si la tienes activada, Android puede incluir los datos locales de la app en la copia guardada en tu propia cuenta de Google. Esto lo controlas tú y Google, no nosotros.'], f'El tratamiento por parte de Google se rige por la {G("es")}Política de privacidad de Google</a>.']),
 ('6. Compartir y exportar', ['La app solo comparte algo cuando tú lo pides: por ejemplo el mensaje «Compartir con un amigo», la exportación CSV o los comentarios que decidas enviar. Se usa el menú de compartir o el portapapeles de tu teléfono y tú decides adónde va el contenido.']),
 ('7. Eliminar tus datos', ['Puedes borrar todos los registros en <em>Ajustes → Borrar todos los datos</em>. Al desinstalar la app se elimina todo lo que guardó en tu dispositivo.']),
 ('8. Información de salud', ['Las respuestas sobre apretar los dientes, morderse las uñas o la postura pueden estar relacionadas con tu salud. Se guardan solo en tu dispositivo y nunca nos llegan. La app es una herramienta de conciencia y no un producto sanitario; no diagnostica ni trata ninguna enfermedad.']),
 ('9. Menores', ['La app no está dirigida a menores de 13 años y no recopilamos a sabiendas información de ellos.']),
 ('10. Tus derechos', ['Según el RGPD y otras leyes de protección de datos, tienes derecho a acceder, rectificar y suprimir tus datos personales. Como no guardamos ninguno de tus datos, puedes ejercer estos derechos directamente en la app. Para cualquier duda, escríbenos a la dirección indicada arriba.']),
 ('11. Cambios', ['Si esta política cambia, actualizaremos esta página y la fecha de arriba. Los cambios importantes también se indicarán en las notas de actualización de la app.'])])

P['fr'] = dict(title='Politique de confidentialité', meta='{b} (également publiée sous les noms Teeth Apart, Farkında et d\'autres noms locaux) · En vigueur le 7 décembre 2026',
 box='<strong>En bref :</strong> l\'app n\'a ni compte, ni serveur, ni publicité, ni outil d\'analyse. Tout ce que tu saisis reste sur ton téléphone.',
 s=[('1. Qui sommes-nous', [f'L\'app est développée par Aydın Coşkunırmak, développeur indépendant basé à İstanbul, en Turquie (« nous »). Contact : {E}.']),
 ('2. Ce que l\'app enregistre', ['Quand tu utilises l\'app, les éléments suivants sont enregistrés <strong>uniquement sur ton appareil</strong> :', ['tes réponses aux check-ins (par exemple « dents écartées » ou « je serre », mains, posture, eau) et l\'heure de chaque check-in ;', 'la situation que tu choisis éventuellement (travail, réunion, téléphone, voiture, repos) ;', 'tes réglages (langue, habitudes suivies, nombre et options des rappels).'], 'Nous ne recevons jamais ces informations. Elles ne sont envoyées ni à nous ni à un serveur que nous exploitons, car nous n\'en exploitons aucun. Les check-ins de plus de 90 jours sont supprimés automatiquement.']),
 ('3. Notifications', ['Les rappels sont programmés localement par le système de ton téléphone. Aucun service push ni serveur distant n\'est utilisé. Tu peux désactiver les notifications à tout moment dans l\'app ou dans les réglages du téléphone.']),
 ('4. Ce que nous ne faisons pas', [['Nous ne te demandons pas de créer un compte et ne collectons ni ton nom, ni ton e-mail, ni ton numéro, ni ta position.', 'Nous n\'utilisons aucun SDK de publicité, d\'analyse, de rapport de plantage ou de suivi.', 'Nous ne vendons, ne louons ni ne partageons tes données, puisque nous ne les avons pas.']]),
 ('5. Services fournis par Google', [['<strong>Google Play</strong> distribue l\'app et ses mises à jour. Si tu laisses une note via la fenêtre d\'avis intégrée, c\'est Google Play qui la gère.', 'Les <strong>abonnements</strong> (s\'ils sont proposés) sont achetés et gérés via Google Play Billing. Google traite les données de paiement ; nous recevons seulement la confirmation qu\'un abonnement est actif.', '<strong>Sauvegarde Android :</strong> si tu as activé la sauvegarde de l\'appareil, Android peut inclure les données locales de l\'app dans la sauvegarde de ton propre compte Google. Cela dépend de toi et de Google, pas de nous.'], f'Le traitement effectué par Google est régi par les {G("fr")}Règles de confidentialité de Google</a>.']),
 ('6. Partage et export', ['L\'app ne partage quelque chose que si tu le demandes : par exemple le message « Partager avec un ami », l\'export CSV ou un avis que tu choisis d\'envoyer. Le menu de partage ou le presse-papiers de ton téléphone est utilisé et c\'est toi qui décides où va le contenu.']),
 ('7. Supprimer tes données', ['Tu peux supprimer tous les check-ins dans <em>Réglages → Supprimer toutes les données</em>. Désinstaller l\'app efface tout ce qu\'elle a enregistré sur ton appareil.']),
 ('8. Informations de santé', ['Les réponses sur le serrement des dents, les ongles rongés ou la posture peuvent concerner ta santé. Elles restent uniquement sur ton appareil et ne nous sont jamais transmises. L\'app est un outil de prise de conscience, pas un dispositif médical ; elle ne diagnostique ni ne traite aucune affection.']),
 ('9. Enfants', ['L\'app ne s\'adresse pas aux enfants de moins de 13 ans et nous ne collectons sciemment aucune information les concernant.']),
 ('10. Tes droits', ['En vertu du RGPD et d\'autres lois sur la protection des données, tu as le droit d\'accéder à tes données personnelles, de les rectifier et de les effacer. Comme nous ne détenons aucune de tes données, tu peux exercer ces droits directement dans l\'app. Pour toute question, écris-nous à l\'adresse ci-dessus.']),
 ('11. Modifications', ['Si cette politique change, nous mettrons à jour cette page et la date ci-dessus. Les changements importants seront aussi signalés dans les notes de mise à jour de l\'app.'])])

P['pt'] = dict(title='Política de privacidade', meta='{b} (também publicado como Teeth Apart, Farkında e outros nomes locais) · Em vigor a partir de 7 de dezembro de 2026',
 box='<strong>Resumindo:</strong> o app não tem contas, servidores, anúncios nem ferramentas de análise. Tudo o que você registra fica no seu celular.',
 s=[('1. Quem somos', [f'O app é desenvolvido por Aydın Coşkunırmak, desenvolvedor independente de Istambul, Turquia ("nós"). Contato: {E}.']),
 ('2. O que o app armazena', ['Quando você usa o app, o seguinte é salvo <strong>somente no seu aparelho</strong>:', ['suas respostas de check-in (por exemplo "dentes separados" ou "apertando", mãos, postura, água) e o horário de cada check-in;', 'a situação que você escolher, se quiser (trabalhando, reunião, celular, dirigindo, descansando);', 'suas configurações (idioma, hábitos acompanhados, número e opções de lembretes).'], 'Nunca recebemos essas informações. Elas não são enviadas para nós nem para nenhum servidor nosso, porque não temos servidores. Check-ins com mais de 90 dias são apagados automaticamente.']),
 ('3. Notificações', ['Os lembretes são agendados localmente pelo sistema do seu celular. Nenhum serviço de push ou servidor remoto é usado. Você pode desativar as notificações a qualquer momento no app ou nas configurações do celular.']),
 ('4. O que não fazemos', [['Não pedimos que você crie conta nem coletamos nome, e-mail, telefone ou localização.', 'Não usamos SDKs de anúncios, análise, relatórios de falhas ou rastreamento.', 'Não vendemos, alugamos nem compartilhamos seus dados, porque não os temos.']]),
 ('5. Serviços do Google', [['O <strong>Google Play</strong> distribui o app e suas atualizações. Se você avaliar pelo pedido de avaliação no app, isso é feito pelo Google Play.', 'As <strong>assinaturas</strong> (se oferecidas) são compradas e gerenciadas pelo Google Play Faturamento. O Google processa os dados de pagamento; recebemos apenas a confirmação de que a assinatura está ativa.', '<strong>Backup do Android:</strong> se o backup do aparelho estiver ativado, o Android pode incluir os dados locais do app no backup da sua própria conta Google. Isso é controlado por você e pelo Google, não por nós.'], f'O tratamento feito pelo Google segue a {G("pt-BR")}Política de Privacidade do Google</a>.']),
 ('6. Compartilhamento e exportação', ['O app só compartilha algo quando você pede: por exemplo a mensagem "Compartilhar com um amigo", a exportação CSV ou um feedback que você decidir enviar. É usado o menu de compartilhamento ou a área de transferência do celular, e você decide para onde o conteúdo vai.']),
 ('7. Apagar seus dados', ['Você pode apagar todos os check-ins em <em>Ajustes → Apagar todos os dados</em>. Desinstalar o app remove tudo o que ele salvou no aparelho.']),
 ('8. Informações de saúde', ['Respostas sobre apertar os dentes, roer unhas ou postura podem estar ligadas à sua saúde. Elas ficam só no seu aparelho e nunca são enviadas para nós. O app é uma ferramenta de conscientização, não um dispositivo médico; não diagnostica nem trata nenhuma condição.']),
 ('9. Crianças', ['O app não é destinado a menores de 13 anos e não coletamos intencionalmente informações deles.']),
 ('10. Seus direitos', ['Pela LGPD, pelo GDPR e por outras leis de proteção de dados, você tem direito de acessar, corrigir e excluir seus dados pessoais. Como não guardamos nenhum dado seu, você pode exercer esses direitos diretamente no app. Em caso de dúvida, escreva para o endereço acima.']),
 ('11. Alterações', ['Se esta política mudar, atualizaremos esta página e a data acima. Mudanças importantes também serão informadas nas notas de atualização do app.'])])

P['it'] = dict(title='Informativa sulla privacy', meta='{b} (pubblicata anche come Teeth Apart, Farkında e con altri nomi locali) · In vigore dal 7 dicembre 2026',
 box='<strong>In breve:</strong> l\'app non ha account, server, pubblicità né strumenti di analisi. Tutto ciò che inserisci resta sul tuo telefono.',
 s=[('1. Chi siamo', [f'L\'app è sviluppata da Aydın Coşkunırmak, sviluppatore indipendente con sede a İstanbul, Turchia ("noi"). Contatto: {E}.']),
 ('2. Cosa salva l\'app', ['Quando usi l\'app, i seguenti dati vengono salvati <strong>solo sul tuo dispositivo</strong>:', ['le tue risposte ai check-in (ad es. "denti separati" o "sto serrando", mani, postura, acqua) e l\'orario di ogni check-in;', 'la situazione che scegli facoltativamente (lavoro, riunione, telefono, guida, riposo);', 'le tue impostazioni (lingua, abitudini monitorate, numero e opzioni dei promemoria).'], 'Non riceviamo mai queste informazioni. Non vengono inviate a noi né a server da noi gestiti, perché non ne gestiamo. I check-in più vecchi di 90 giorni vengono eliminati automaticamente.']),
 ('3. Notifiche', ['I promemoria sono programmati localmente dal sistema del tuo telefono. Non vengono usati servizi push né server remoti. Puoi disattivare le notifiche in qualsiasi momento nell\'app o nelle impostazioni del telefono.']),
 ('4. Cosa non facciamo', [['Non ti chiediamo di creare un account e non raccogliamo nome, e-mail, numero di telefono o posizione.', 'Non usiamo SDK di pubblicità, analisi, segnalazione arresti anomali o tracciamento.', 'Non vendiamo, affittiamo né condividiamo i tuoi dati, perché non li abbiamo.']]),
 ('5. Servizi forniti da Google', [['<strong>Google Play</strong> distribuisce l\'app e i suoi aggiornamenti. Se lasci una valutazione dalla finestra di recensione integrata, è gestita da Google Play.', 'Gli <strong>abbonamenti</strong> (se offerti) sono acquistati e gestiti tramite Google Play Billing. Google elabora i dati di pagamento; noi riceviamo solo la conferma che l\'abbonamento è attivo.', '<strong>Backup Android:</strong> se hai attivato il backup del dispositivo, Android può includere i dati locali dell\'app nel backup del tuo account Google. Questo dipende da te e da Google, non da noi.'], f'Il trattamento da parte di Google è regolato dalle {G("it")}Norme sulla privacy di Google</a>.']),
 ('6. Condivisione ed esportazione', ['L\'app condivide qualcosa solo quando lo chiedi tu: ad esempio il messaggio "Condividi con un amico", l\'esportazione CSV o un feedback che scegli di inviare. Viene usato il menu di condivisione o gli appunti del telefono e decidi tu dove va il contenuto.']),
 ('7. Eliminare i tuoi dati', ['Puoi eliminare tutti i check-in in <em>Impostazioni → Elimina tutti i dati</em>. Disinstallando l\'app viene cancellato tutto ciò che ha salvato sul dispositivo.']),
 ('8. Informazioni sulla salute', ['Le risposte su bruxismo, unghie rosicchiate o postura possono riguardare la tua salute. Restano solo sul tuo dispositivo e non ci vengono mai trasmesse. L\'app è uno strumento di consapevolezza, non un dispositivo medico; non diagnostica né cura alcuna condizione.']),
 ('9. Minori', ['L\'app non è rivolta a minori di 13 anni e non raccogliamo consapevolmente informazioni che li riguardano.']),
 ('10. I tuoi diritti', ['In base al GDPR e ad altre leggi sulla protezione dei dati, hai diritto di accedere, rettificare e cancellare i tuoi dati personali. Poiché non conserviamo nessun tuo dato, puoi esercitare questi diritti direttamente nell\'app. Per qualsiasi domanda scrivici all\'indirizzo sopra.']),
 ('11. Modifiche', ['Se questa informativa cambia, aggiorneremo questa pagina e la data sopra. Le modifiche importanti saranno indicate anche nelle note di aggiornamento dell\'app.'])])

P['ja'] = dict(title='プライバシーポリシー', meta='{b}(Teeth Apart、Farkında などの名称でも公開)· 2026年12月7日施行',
 box='<strong>要約:</strong>このアプリにはアカウント、サーバー、広告、分析ツールはありません。入力した内容はすべてお使いのスマートフォンに保存されます。',
 s=[('1. 運営者', [f'本アプリは、トルコ・イスタンブールの個人開発者 Aydın Coşkunırmak(以下「当方」)が開発しています。お問い合わせ:{E}']),
 ('2. アプリが保存する情報', ['アプリの利用時、以下の情報が<strong>お使いの端末内にのみ</strong>保存されます。', ['チェックインの回答(例:「歯が離れている」「食いしばっている」、手、姿勢、水分)と各チェックインの時刻', '任意で選択した状況(仕事中、会議中、スマホ中、運転中、休憩中)', '設定(言語、記録する習慣、通知の回数と各種オプション)'], 'これらの情報が当方に届くことはありません。当方はサーバーを運用していないため、当方やいかなるサーバーにも送信されません。90日以上前のチェックインは自動的に削除されます。']),
 ('3. 通知', ['リマインダーは端末のOSがローカルで予約します。プッシュサービスやリモートサーバーは使用しません。通知はアプリ内または端末の設定からいつでもオフにできます。']),
 ('4. 当方が行わないこと', [['アカウント作成は不要で、氏名、メールアドレス、電話番号、位置情報は収集しません。', '広告、分析、クラッシュレポート、トラッキング用のSDKは使用していません。', 'データを保有していないため、販売、貸与、共有することもありません。']]),
 ('5. Google が提供するサービス', [['<strong>Google Play</strong> がアプリとアップデートを配信します。アプリ内のレビュー画面から評価した場合、その処理は Google Play が行います。', '<strong>サブスクリプション</strong>(提供する場合)は Google Play 請求サービスで購入・管理されます。支払い情報は Google が処理し、当方は有効であることの確認のみ受け取ります。', '<strong>Android バックアップ:</strong>端末のバックアップを有効にしている場合、Android がアプリのローカルデータをご自身の Google アカウントのバックアップに含めることがあります。これは当方ではなく、ご本人と Google が管理します。'], f'Google による処理には {G("ja")}Google プライバシー ポリシー</a>が適用されます。']),
 ('6. 共有とエクスポート', ['アプリが何かを共有するのは、ご自身が操作したときだけです(「友だちにシェア」のメッセージ、CSVエクスポート、送信を選んだフィードバックなど)。端末の共有メニューやクリップボードを使い、送り先はご自身で決めます。']),
 ('7. データの削除', ['<em>設定 → すべてのデータを削除</em> からチェックインをすべて削除できます。アプリをアンインストールすると、端末に保存されたデータはすべて消去されます。']),
 ('8. 健康に関する情報', ['食いしばり、爪かみ、姿勢に関する回答は健康に関わる場合があります。これらは端末内にのみ保存され、当方に送信されることはありません。本アプリは気づきのためのツールであり、医療機器ではありません。いかなる疾患の診断や治療も行いません。']),
 ('9. 子ども', ['本アプリは13歳未満の子どもを対象としておらず、当方が意図的に子どもの情報を収集することはありません。']),
 ('10. お客様の権利', ['個人情報保護法、GDPR などの法令に基づき、個人データの開示、訂正、削除を求める権利があります。当方はお客様のデータを保有していないため、これらの権利はアプリ内で直接行使できます。ご不明な点は上記のアドレスまでご連絡ください。']),
 ('11. 変更', ['本ポリシーを変更する場合は、このページと上記の日付を更新します。重要な変更はアプリの更新情報でもお知らせします。'])])

P['ko'] = dict(title='개인정보 처리방침', meta='{b} (Teeth Apart, Farkında 등 다른 이름으로도 출시) · 2026년 12월 7일 시행',
 box='<strong>요약:</strong> 이 앱에는 계정, 서버, 광고, 분석 도구가 없어요. 입력한 모든 내용은 휴대폰에만 저장돼요.',
 s=[('1. 운영자', [f'이 앱은 튀르키예 이스탄불에 있는 독립 개발자 Aydın Coşkunırmak("당사")이 개발했습니다. 문의: {E}']),
 ('2. 앱이 저장하는 정보', ['앱을 사용하면 다음 정보가 <strong>사용자의 기기에만</strong> 저장됩니다.', ['체크인 응답(예: "치아 떨어짐" 또는 "악물고 있음", 손, 자세, 물)과 각 체크인 시간', '선택적으로 고른 상황(업무 중, 회의 중, 휴대폰 사용 중, 운전 중, 휴식 중)', '설정(언어, 기록하는 습관, 알림 횟수와 옵션)'], '당사는 이 정보를 받지 않습니다. 당사는 서버를 운영하지 않으므로 당사나 어떤 서버로도 전송되지 않습니다. 90일이 지난 체크인은 자동으로 삭제됩니다.']),
 ('3. 알림', ['알림은 휴대폰 운영체제가 기기에서 직접 예약합니다. 푸시 서비스나 원격 서버를 사용하지 않습니다. 앱이나 휴대폰 설정에서 언제든 알림을 끌 수 있습니다.']),
 ('4. 당사가 하지 않는 것', [['계정 생성을 요구하지 않으며 이름, 이메일, 전화번호, 위치를 수집하지 않습니다.', '광고, 분석, 오류 보고, 추적 SDK를 사용하지 않습니다.', '데이터를 보유하지 않으므로 판매, 대여, 공유하지 않습니다.']]),
 ('5. Google이 제공하는 서비스', [['<strong>Google Play</strong>가 앱과 업데이트를 배포합니다. 앱 내 평가 창에서 평점을 남기면 Google Play가 처리합니다.', '<strong>구독</strong>(제공되는 경우)은 Google Play 결제를 통해 구매·관리됩니다. 결제 정보는 Google이 처리하며, 당사는 구독이 활성 상태라는 확인만 받습니다.', '<strong>Android 백업:</strong> 기기 백업을 켠 경우 Android가 앱의 로컬 데이터를 본인의 Google 계정 백업에 포함할 수 있습니다. 이는 당사가 아닌 사용자와 Google이 관리합니다.'], f'Google의 처리에는 {G("ko")}Google 개인정보처리방침</a>이 적용됩니다.']),
 ('6. 공유 및 내보내기', ['앱은 사용자가 요청할 때만 무언가를 공유합니다(예: "친구에게 공유" 메시지, CSV 내보내기, 보내기로 선택한 피드백). 휴대폰의 공유 메뉴나 클립보드를 사용하며, 어디로 보낼지는 사용자가 결정합니다.']),
 ('7. 데이터 삭제', ['<em>설정 → 모든 데이터 삭제</em>에서 모든 체크인을 삭제할 수 있습니다. 앱을 삭제하면 기기에 저장된 모든 데이터가 지워집니다.']),
 ('8. 건강 관련 정보', ['이 악물기, 손톱 뜯기, 자세에 관한 응답은 건강과 관련될 수 있습니다. 이 정보는 기기에만 저장되며 당사로 전송되지 않습니다. 이 앱은 알아차림을 돕는 도구이며 의료기기가 아니고, 어떤 질환도 진단하거나 치료하지 않습니다.']),
 ('9. 아동', ['이 앱은 13세 미만 아동을 대상으로 하지 않으며, 당사는 아동의 정보를 의도적으로 수집하지 않습니다.']),
 ('10. 사용자의 권리', ['개인정보 보호법, GDPR 등 관련 법률에 따라 개인정보의 열람, 정정, 삭제를 요구할 권리가 있습니다. 당사는 사용자의 데이터를 보유하지 않으므로 이 권리는 앱에서 직접 행사할 수 있습니다. 문의 사항은 위 주소로 연락해 주세요.']),
 ('11. 변경', ['이 방침이 변경되면 이 페이지와 위의 날짜를 업데이트합니다. 중요한 변경 사항은 앱 업데이트 안내에도 표시합니다.'])])

P['zh'] = dict(title='隱私權政策', meta='{b}(亦以 Teeth Apart、Farkında 等名稱發行)· 自 2026 年 12 月 7 日起生效',
 box='<strong>簡單來說:</strong>本 App 沒有帳號、伺服器、廣告或分析工具。你輸入的一切都只留在你的手機上。',
 s=[('1. 關於我們', [f'本 App 由土耳其伊斯坦堡的獨立開發者 Aydın Coşkunırmak(以下稱「我們」)開發。聯絡方式:{E}']),
 ('2. App 儲存的資料', ['使用本 App 時,下列資料<strong>只會儲存在你的裝置上</strong>:', ['你的檢查回答(例如「牙齒分開」或「咬緊中」、手、姿勢、喝水)以及每次檢查的時間;', '你選擇性填寫的情境(工作中、開會中、用手機、開車中、休息中);', '你的設定(語言、追蹤的習慣、提醒次數與選項)。'], '我們從不會收到這些資料。由於我們不經營任何伺服器,資料不會傳送給我們或任何伺服器。超過 90 天的檢查紀錄會自動刪除。']),
 ('3. 通知', ['提醒由手機作業系統在本機排程,不使用推播服務或遠端伺服器。你可以隨時在 App 內或手機設定中關閉通知。']),
 ('4. 我們不會做的事', [['我們不要求建立帳號,也不收集你的姓名、電子郵件、電話號碼或位置。', '我們不使用任何廣告、分析、當機回報或追蹤 SDK。', '我們不會出售、出租或分享你的資料,因為我們沒有你的資料。']]),
 ('5. Google 提供的服務', [['<strong>Google Play</strong> 負責發佈 App 及其更新。若你透過 App 內的評分視窗評分,將由 Google Play 處理。', '<strong>訂閱</strong>(如有提供)透過 Google Play 帳款服務購買與管理。付款資料由 Google 處理,我們只會收到訂閱有效的確認。', '<strong>Android 備份:</strong>若你開啟了裝置備份,Android 可能會將 App 的本機資料納入你自己 Google 帳戶中的備份。這由你與 Google 控制,而非我們。'], f'Google 的資料處理適用 {G("zh-TW")}Google 隱私權政策</a>。']),
 ('6. 分享與匯出', ['只有在你要求時,App 才會分享內容,例如「分享給朋友」訊息、CSV 匯出或你選擇傳送的意見回饋。這些會使用手機本身的分享選單或剪貼簿,內容去向由你決定。']),
 ('7. 刪除資料', ['你可以在<em>設定 → 刪除所有資料</em>中刪除所有檢查紀錄。解除安裝 App 後,其在裝置上儲存的所有資料都會被移除。']),
 ('8. 健康相關資訊', ['關於咬牙、咬指甲或姿勢的回答可能與你的健康有關。這些資料只儲存在你的裝置上,絕不會傳送給我們。本 App 是提升覺察的工具,並非醫療器材,不會診斷或治療任何疾病。']),
 ('9. 兒童', ['本 App 不以 13 歲以下兒童為對象,我們也不會故意收集兒童的任何資訊。']),
 ('10. 你的權利', ['依據個人資料保護相關法律(例如 GDPR),你有權查閱、更正及刪除你的個人資料。由於我們不持有你的任何資料,你可以直接在 App 內行使這些權利。如有任何問題,請寫信至上方地址。']),
 ('11. 政策變更', ['若本政策有所變更,我們會更新本頁面及上方的生效日期。重大變更也會在 App 的更新說明中告知。'])])

P['hi'] = dict(title='गोपनीयता नीति', meta='{b} (Teeth Apart, Farkında और अन्य स्थानीय नामों से भी प्रकाशित) · 7 दिसंबर 2026 से प्रभावी',
 box='<strong>संक्षेप में:</strong> इस ऐप में कोई अकाउंट, सर्वर, विज्ञापन या एनालिटिक्स नहीं है। आप जो भी दर्ज करते हैं, वह आपके फ़ोन में ही रहता है।',
 s=[('1. हम कौन हैं', [f'यह ऐप इस्तांबुल, तुर्किये के स्वतंत्र डेवलपर Aydın Coşkunırmak ("हम") द्वारा बनाया गया है। संपर्क: {E}']),
 ('2. ऐप क्या सहेजता है', ['ऐप इस्तेमाल करने पर नीचे दी गई जानकारी <strong>केवल आपके डिवाइस पर</strong> सहेजी जाती है:', ['आपके चेक-इन जवाब (जैसे "दांत अलग" या "भींच रहा हूँ", हाथ, पोस्चर, पानी) और हर चेक-इन का समय;', 'वैकल्पिक रूप से चुनी गई स्थिति (काम, मीटिंग, फ़ोन, ड्राइविंग, आराम);', 'आपकी सेटिंग्स (भाषा, ट्रैक की गई आदतें, रिमाइंडर की संख्या और विकल्प)।'], 'यह जानकारी हमें कभी नहीं मिलती। यह हमें या हमारे किसी सर्वर पर नहीं भेजी जाती, क्योंकि हम कोई सर्वर नहीं चलाते। 90 दिन से पुराने चेक-इन अपने आप हट जाते हैं।']),
 ('3. सूचनाएँ', ['रिमाइंडर आपके फ़ोन का ऑपरेटिंग सिस्टम डिवाइस पर ही शेड्यूल करता है। कोई पुश सेवा या रिमोट सर्वर इस्तेमाल नहीं होता। आप ऐप या फ़ोन की सेटिंग्स से कभी भी सूचनाएँ बंद कर सकते हैं।']),
 ('4. हम क्या नहीं करते', [['हम अकाउंट बनाने को नहीं कहते और आपका नाम, ईमेल, फ़ोन नंबर या लोकेशन नहीं लेते।', 'हम विज्ञापन, एनालिटिक्स, क्रैश रिपोर्टिंग या ट्रैकिंग SDK इस्तेमाल नहीं करते।', 'हम आपका डेटा न बेचते हैं, न किराए पर देते हैं, न साझा करते हैं, क्योंकि वह हमारे पास है ही नहीं।']]),
 ('5. Google की सेवाएँ', [['<strong>Google Play</strong> ऐप और उसके अपडेट उपलब्ध कराता है। अगर आप ऐप के अंदर रेटिंग विंडो से रेटिंग देते हैं, तो उसे Google Play संभालता है।', '<strong>सब्सक्रिप्शन</strong> (यदि उपलब्ध हों) Google Play बिलिंग से खरीदे और प्रबंधित किए जाते हैं। भुगतान की जानकारी Google संभालता है; हमें केवल यह पुष्टि मिलती है कि सब्सक्रिप्शन सक्रिय है।', '<strong>Android बैकअप:</strong> अगर आपने डिवाइस बैकअप चालू किया है, तो Android ऐप के लोकल डेटा को आपके अपने Google अकाउंट के बैकअप में शामिल कर सकता है। यह आपके और Google के नियंत्रण में है, हमारे नहीं।'], f'Google द्वारा प्रोसेसिंग पर {G("hi")}Google की निजता नीति</a> लागू होती है।']),
 ('6. शेयर और एक्सपोर्ट', ['ऐप तभी कुछ शेयर करता है जब आप चाहें, जैसे "दोस्त के साथ शेयर करें" संदेश, CSV एक्सपोर्ट या आपकी भेजी गई प्रतिक्रिया। इसके लिए फ़ोन का शेयर मेनू या क्लिपबोर्ड इस्तेमाल होता है और सामग्री कहाँ जाएगी, यह आप तय करते हैं।']),
 ('7. अपना डेटा हटाना', ['आप <em>सेटिंग्स → सारा डेटा हटाएँ</em> से सभी चेक-इन हटा सकते हैं। ऐप अनइंस्टॉल करने पर डिवाइस पर सहेजी गई हर चीज़ मिट जाती है।']),
 ('8. स्वास्थ्य संबंधी जानकारी', ['दांत भींचने, नाखून चबाने या पोस्चर से जुड़े जवाब आपके स्वास्थ्य से संबंधित हो सकते हैं। ये केवल आपके डिवाइस पर रहते हैं और हमें कभी नहीं भेजे जाते। यह ऐप जागरूकता का साधन है, कोई चिकित्सा उपकरण नहीं; यह किसी बीमारी का निदान या इलाज नहीं करता।']),
 ('9. बच्चे', ['यह ऐप 13 वर्ष से कम उम्र के बच्चों के लिए नहीं है और हम जानबूझकर उनसे कोई जानकारी नहीं लेते।']),
 ('10. आपके अधिकार', ['डेटा संरक्षण कानूनों (जैसे भारत का DPDP अधिनियम या GDPR) के तहत आपको अपने व्यक्तिगत डेटा तक पहुँचने, उसे सुधारने और हटाने का अधिकार है। चूँकि हमारे पास आपका कोई डेटा नहीं है, आप ये अधिकार सीधे ऐप में इस्तेमाल कर सकते हैं। किसी भी सवाल के लिए ऊपर दिए पते पर लिखें।']),
 ('11. बदलाव', ['अगर यह नीति बदलती है, तो हम यह पेज और ऊपर दी गई तारीख अपडेट करेंगे। बड़े बदलाव ऐप के अपडेट नोट्स में भी बताए जाएँगे।'])])

P['ar'] = dict(title='سياسة الخصوصية', meta='{b} (يُنشر أيضًا باسم Teeth Apart وFarkında وأسماء محلية أخرى) · سارية اعتبارًا من 7 ديسمبر 2026',
 box='<strong>باختصار:</strong> لا يحتوي التطبيق على حسابات أو خوادم أو إعلانات أو أدوات تحليل. كل ما تُدخله يبقى على هاتفك.',
 s=[('1. من نحن', [f'طوّر التطبيقَ Aydın Coşkunırmak، وهو مطوّر مستقل مقيم في إسطنبول، تركيا («نحن»). للتواصل: {E}']),
 ('2. ما الذي يحفظه التطبيق', ['عند استخدام التطبيق تُحفظ البيانات التالية <strong>على جهازك فقط</strong>:', ['إجاباتك في التسجيلات (مثل «الأسنان متباعدة» أو «أشد أسناني»، اليدان، الوضعية، الماء) ووقت كل تسجيل؛', 'الموقف الذي تختاره اختياريًا (أعمل، اجتماع، على الهاتف، أقود، أستريح)؛', 'إعداداتك (اللغة، العادات المتابَعة، عدد التذكيرات وخياراتها).'], 'لا تصلنا هذه المعلومات أبدًا، ولا تُرسل إلينا أو إلى أي خادم، لأننا لا نشغّل أي خوادم. تُحذف التسجيلات التي مضى عليها أكثر من 90 يومًا تلقائيًا.']),
 ('3. الإشعارات', ['يجدول نظام تشغيل هاتفك التذكيرات محليًا، دون أي خدمة إشعارات فورية أو خادم بعيد. يمكنك إيقاف الإشعارات في أي وقت من التطبيق أو من إعدادات الهاتف.']),
 ('4. ما لا نفعله', [['لا نطلب منك إنشاء حساب، ولا نجمع اسمك أو بريدك الإلكتروني أو رقم هاتفك أو موقعك.', 'لا نستخدم أي أدوات للإعلانات أو التحليلات أو تقارير الأعطال أو التتبع.', 'لا نبيع بياناتك ولا نؤجرها ولا نشاركها، لأنها ليست لدينا.']]),
 ('5. خدمات تقدّمها Google', [['يوزّع <strong>Google Play</strong> التطبيق وتحديثاته. إذا قيّمت التطبيق من نافذة التقييم داخله، فإن Google Play هو من يتولى ذلك.', 'تُشترى <strong>الاشتراكات</strong> (إن وُجدت) وتُدار عبر نظام الفوترة في Google Play. تعالج Google بيانات الدفع، ولا نتلقى سوى تأكيد بأن الاشتراك فعّال.', '<strong>النسخ الاحتياطي في Android:</strong> إذا فعّلت النسخ الاحتياطي للجهاز، فقد يُدرج Android بيانات التطبيق المحلية في النسخة الاحتياطية بحسابك على Google. هذا بيدك وبيد Google، لا بأيدينا.'], f'تخضع معالجة Google لـ{G("ar")}سياسة خصوصية Google</a>.']),
 ('6. المشاركة والتصدير', ['لا يشارك التطبيق شيئًا إلا عندما تطلب ذلك، مثل رسالة «شارك مع صديق» أو تصدير CSV أو ملاحظات تختار إرسالها. يُستخدم لذلك قائمة المشاركة أو الحافظة في هاتفك، وأنت من يقرر أين يذهب المحتوى.']),
 ('7. حذف بياناتك', ['يمكنك حذف جميع التسجيلات من <em>الإعدادات ← حذف جميع البيانات</em>. وعند إلغاء تثبيت التطبيق يُحذف كل ما حفظه على جهازك.']),
 ('8. المعلومات الصحية', ['قد تتعلق الإجابات عن شد الأسنان أو قضم الأظافر أو الوضعية بصحتك. تُحفظ على جهازك فقط ولا تُرسل إلينا أبدًا. التطبيق أداة للوعي وليس جهازًا طبيًا، ولا يشخّص أي حالة أو يعالجها.']),
 ('9. الأطفال', ['التطبيق غير موجّه للأطفال دون 13 عامًا، ولا نجمع عن قصد أي معلومات منهم.']),
 ('10. حقوقك', ['بموجب قوانين حماية البيانات (مثل نظام حماية البيانات الشخصية أو اللائحة العامة لحماية البيانات GDPR) يحق لك الوصول إلى بياناتك الشخصية وتصحيحها وحذفها. ولأننا لا نحتفظ بأي من بياناتك، يمكنك ممارسة هذه الحقوق مباشرة داخل التطبيق. لأي سؤال راسلنا على العنوان أعلاه.']),
 ('11. التغييرات', ['إذا تغيّرت هذه السياسة فسنحدّث هذه الصفحة والتاريخ أعلاه، وسنشير إلى التغييرات المهمة في ملاحظات تحديث التطبيق.'])])

# ---------------- KOŞULLAR ----------------
T = {}
def terms(title, meta, s1, s2, box, s3h, s3p, s3l, s4, s5, s6, s7, s8, s9, heads):
    h = heads
    return dict(title=title, meta=meta, s=[(h[0], [s1]), (h[1], [s2]), ('BOX', [box]), (s3h, [s3p, s3l]),
        (h[2], [s4]), (h[3], [s5]), (h[4], [s6]), (h[5], [s7]), (h[6], [s8]), (h[7], [s9])])

T['de'] = terms('Nutzungsbedingungen', '{b} (auch als Teeth Apart, Farkında und unter weiteren lokalen Namen veröffentlicht) · Gültig ab 7. Dezember 2026',
 f'Mit dem Herunterladen oder Nutzen der App stimmst du diesen Bedingungen zu. Wenn du nicht zustimmst, nutze die App bitte nicht. Anbieter ist Aydın Coşkunırmak („wir“), Kontakt {E}.',
 'Die App erinnert dich zu zufälligen Zeiten und lässt dich festhalten, ob du die Zähne zusammenpresst, Nägel kaust, krumm sitzt oder das Trinken vergisst, und zeigt Muster in deinen eigenen Antworten.',
 '<strong>Keine medizinische Beratung.</strong> Die App ist ein Achtsamkeits- und Gewohnheits-Tool, kein Medizinprodukt. Sie diagnostiziert, behandelt, heilt oder verhindert keine Erkrankung. Tipps in der App sind allgemeine Informationen. Bei Kieferschmerzen, Zahnabrieb, Kopfschmerzen, Kiefersperre oder anderen Beschwerden wende dich an eine Zahnärztin, einen Zahnarzt oder eine Ärztin bzw. einen Arzt.',
 '3. Abonnements', 'Die App hat eine kostenlose Version und ein optionales kostenpflichtiges Abo („Pro“), das über Google Play als Wochen- oder Jahresplan verkauft wird. In der kostenlosen Version kannst du bis zu 2 Gewohnheiten mit bis zu 6 Erinnerungen am Tag verfolgen. Pro bietet alle Gewohnheiten, alle Einblicke, bis zu 12 Erinnerungen am Tag und den CSV-Export.',
 ['Preise werden vor dem Kauf in der App und bei Google Play angezeigt.', 'Ein kostenloser Testzeitraum (falls angeboten) geht in ein kostenpflichtiges Abo über, wenn du nicht vorher kündigst.', 'Abos verlängern sich automatisch bis zur Kündigung. Du kannst jederzeit unter Google Play → Zahlungen &amp; Abos → Abos kündigen; der Zugang bleibt bis zum Ende des bezahlten Zeitraums bestehen.', 'Zahlungen und Erstattungen wickelt Google Play nach eigenen Richtlinien ab.'],
 'Du darfst die App für private, nicht kommerzielle Zwecke nutzen. Du darfst sie nicht kopieren, verändern, zurückentwickeln oder weiterverbreiten, soweit das Gesetz es nicht erlaubt.',
 'Die App, ihr Design, Texte, Icons und Klänge gehören uns oder unseren Lizenzgebern. Diese Bedingungen übertragen dir keine Eigentumsrechte.',
 'Wir können die App oder einzelne Funktionen aktualisieren, ändern oder einstellen. Da deine Daten nur auf deinem Gerät liegen, können wir sie bei Verlust nicht wiederherstellen; du kannst sie jederzeit aus der App exportieren.',
 'Die App wird, soweit gesetzlich zulässig, „wie besehen“ ohne Gewährleistung bereitgestellt. Wir haften nicht für mittelbare oder Folgeschäden aus der Nutzung. Zwingende Verbraucherrechte bleiben unberührt.',
 'Es gilt das Recht der Republik Türkei; zwingende Verbraucherschutzvorschriften deines Wohnsitzlandes bleiben unberührt.',
 'Wir können diese Bedingungen aktualisieren. Die aktuelle Fassung findest du immer auf dieser Seite mit ihrem Gültigkeitsdatum.',
 ['1. Zustimmung', '2. Was die App ist', '4. Zulässige Nutzung', '5. Geistiges Eigentum', '6. Verfügbarkeit und Änderungen', '7. Haftungsausschluss und -beschränkung', '8. Anwendbares Recht', '9. Änderungen dieser Bedingungen'])

T['es'] = terms('Términos de uso', '{b} (también publicada como Teeth Apart, Farkında y otros nombres locales) · Vigentes desde el 7 de diciembre de 2026',
 f'Al descargar o usar la app aceptas estos términos. Si no estás de acuerdo, no uses la app. La ofrece Aydın Coşkunırmak («nosotros»), contacto {E}.',
 'La app envía recordatorios a horas aleatorias, te permite anotar si aprietas los dientes, te muerdes las uñas, te encorvas u olvidas beber agua, y muestra patrones en tus propias respuestas.',
 '<strong>No es consejo médico.</strong> La app es una herramienta de conciencia y hábitos. No es un producto sanitario y no diagnostica, trata, cura ni previene ninguna enfermedad. Los consejos de la app son información general. Si tienes dolor mandibular, desgaste dental, dolores de cabeza, bloqueo de mandíbula u otro síntoma, consulta a un dentista o médico.',
 '3. Suscripciones', 'La app tiene una versión gratuita y una suscripción de pago opcional («Pro») que se vende en Google Play como plan semanal o anual. La versión gratuita te permite seguir hasta 2 hábitos con hasta 6 recordatorios al día. Pro añade todos los hábitos, todas las estadísticas, hasta 12 recordatorios al día y la exportación en CSV.',
 ['Los precios se muestran en la app y en Google Play antes de comprar.', 'La prueba gratuita, si se ofrece, pasa a ser una suscripción de pago salvo que la canceles antes de que termine.', 'Las suscripciones se renuevan automáticamente hasta que las canceles. Puedes cancelar cuando quieras en Google Play → Pagos y suscripciones → Suscripciones; el acceso continúa hasta el final del periodo pagado.', 'Los pagos y reembolsos los gestiona Google Play según sus propias políticas.'],
 'Puedes usar la app con fines personales y no comerciales. No puedes copiarla, modificarla, aplicar ingeniería inversa ni redistribuirla, salvo que la ley lo permita.',
 'La app, su diseño, textos, iconos y sonidos nos pertenecen a nosotros o a nuestros licenciantes. Estos términos no te transfieren ninguna propiedad.',
 'Podemos actualizar, cambiar o retirar la app o cualquier función. Como tus datos están solo en tu dispositivo, no podemos recuperarlos si se pierden; puedes exportarlos desde la app en cualquier momento.',
 'En la medida permitida por la ley, la app se ofrece «tal cual», sin garantías. No somos responsables de daños indirectos o consecuentes derivados de su uso. Nada de esto limita los derechos de consumidor que la ley no permite limitar.',
 'Estos términos se rigen por las leyes de la República de Turquía, sin perjuicio de las normas imperativas de protección al consumidor de tu país de residencia.',
 'Podemos actualizar estos términos. La versión vigente está siempre en esta página con su fecha.',
 ['1. Aceptación', '2. Qué es la app', '4. Uso aceptable', '5. Propiedad intelectual', '6. Disponibilidad y cambios', '7. Exención y limitación de responsabilidad', '8. Ley aplicable', '9. Cambios en estos términos'])

T['fr'] = terms("Conditions d'utilisation", "{b} (également publiée sous les noms Teeth Apart, Farkında et d'autres noms locaux) · En vigueur le 7 décembre 2026",
 f"En téléchargeant ou en utilisant l'app, tu acceptes ces conditions. Si tu n'es pas d'accord, n'utilise pas l'app. Elle est proposée par Aydın Coşkunırmak (« nous »), contact {E}.",
 "L'app envoie des rappels à des heures aléatoires, te permet de noter si tu serres les dents, ronges tes ongles, te tiens voûté ou oublies de boire, et montre des tendances dans tes propres réponses.",
 "<strong>Pas un avis médical.</strong> L'app est un outil de prise de conscience et d'habitudes. Ce n'est pas un dispositif médical : elle ne diagnostique, ne traite, ne guérit ni ne prévient aucune affection. Les conseils de l'app sont des informations générales. En cas de douleur à la mâchoire, d'usure dentaire, de maux de tête, de blocage de la mâchoire ou d'autre symptôme, consulte un dentiste ou un médecin.",
 '3. Abonnements', "L'app propose une version gratuite et un abonnement payant facultatif (« Pro ») vendu sur Google Play sous forme de formule hebdomadaire ou annuelle. La version gratuite permet de suivre jusqu'à 2 habitudes avec jusqu'à 6 rappels par jour. Pro ajoute toutes les habitudes, toutes les analyses, jusqu'à 12 rappels par jour et l'export CSV.",
 ["Les prix sont affichés dans l'app et sur Google Play avant l'achat.", "Un essai gratuit, s'il est proposé, devient un abonnement payant si tu ne l'annules pas avant la fin.", "Les abonnements se renouvellent automatiquement jusqu'à résiliation. Tu peux résilier à tout moment dans Google Play → Paiements et abonnements → Abonnements ; l'accès continue jusqu'à la fin de la période payée.", 'Les paiements et remboursements sont gérés par Google Play selon ses propres règles.'],
 "Tu peux utiliser l'app à des fins personnelles et non commerciales. Tu ne peux pas la copier, la modifier, la décompiler ni la redistribuer, sauf si la loi l'autorise.",
 "L'app, son design, ses textes, icônes et sons nous appartiennent ou appartiennent à nos concédants. Ces conditions ne te transfèrent aucun droit de propriété.",
 "Nous pouvons mettre à jour, modifier ou arrêter l'app ou une fonction. Tes données étant uniquement sur ton appareil, nous ne pouvons pas les récupérer en cas de perte ; tu peux les exporter depuis l'app à tout moment.",
 "Dans les limites permises par la loi, l'app est fournie « en l'état », sans garantie. Nous ne sommes pas responsables des dommages indirects liés à son utilisation. Rien ne limite les droits des consommateurs auxquels la loi interdit de déroger.",
 "Ces conditions sont régies par le droit de la République de Turquie, sans préjudice des règles impératives de protection des consommateurs de ton pays de résidence.",
 'Nous pouvons mettre à jour ces conditions. La version en vigueur est toujours disponible sur cette page avec sa date.',
 ['1. Acceptation', "2. Ce qu'est l'app", '4. Utilisation autorisée', '5. Propriété intellectuelle', '6. Disponibilité et modifications', '7. Exclusion et limitation de responsabilité', '8. Droit applicable', '9. Modifications des conditions'])

T['pt'] = terms('Termos de uso', '{b} (também publicado como Teeth Apart, Farkında e outros nomes locais) · Em vigor a partir de 7 de dezembro de 2026',
 f'Ao baixar ou usar o app, você concorda com estes termos. Se não concordar, não use o app. Ele é oferecido por Aydın Coşkunırmak ("nós"), contato {E}.',
 'O app envia lembretes em horários aleatórios, permite anotar se você está apertando os dentes, roendo unhas, com a postura curvada ou esquecendo de beber água, e mostra padrões nas suas próprias respostas.',
 '<strong>Não é orientação médica.</strong> O app é uma ferramenta de conscientização e hábitos. Não é um dispositivo médico e não diagnostica, trata, cura nem previne nenhuma condição. As dicas do app são informações gerais. Se tiver dor na mandíbula, desgaste dos dentes, dores de cabeça, travamento da mandíbula ou outro sintoma, procure um dentista ou médico.',
 '3. Assinaturas', 'O app tem uma versão gratuita e uma assinatura paga opcional ("Pro") vendida pelo Google Play em plano semanal ou anual. Na versão gratuita você acompanha até 2 hábitos com até 6 lembretes por dia. O Pro inclui todos os hábitos, todos os insights, até 12 lembretes por dia e exportação em CSV.',
 ['Os preços aparecem no app e no Google Play antes da compra.', 'O teste grátis, se oferecido, vira assinatura paga se você não cancelar antes do fim.', 'As assinaturas são renovadas automaticamente até o cancelamento. Cancele quando quiser em Google Play → Pagamentos e assinaturas → Assinaturas; o acesso continua até o fim do período pago.', 'Pagamentos e reembolsos são tratados pelo Google Play conforme as políticas dele.'],
 'Você pode usar o app para fins pessoais e não comerciais. Não pode copiar, modificar, fazer engenharia reversa nem redistribuir o app, exceto quando a lei permitir.',
 'O app, seu design, textos, ícones e sons pertencem a nós ou aos nossos licenciadores. Estes termos não transferem nenhuma propriedade a você.',
 'Podemos atualizar, alterar ou descontinuar o app ou qualquer recurso. Como seus dados ficam só no aparelho, não conseguimos recuperá-los se forem perdidos; você pode exportá-los pelo app a qualquer momento.',
 'Na medida permitida por lei, o app é fornecido "como está", sem garantias. Não nos responsabilizamos por danos indiretos decorrentes do uso. Nada aqui limita direitos do consumidor que a lei não permite limitar.',
 'Estes termos são regidos pelas leis da República da Turquia, sem prejuízo das normas obrigatórias de proteção ao consumidor do seu país.',
 'Podemos atualizar estes termos. A versão vigente está sempre nesta página, com a data.',
 ['1. Aceitação', '2. O que é o app', '4. Uso permitido', '5. Propriedade intelectual', '6. Disponibilidade e alterações', '7. Isenção e limitação de responsabilidade', '8. Lei aplicável', '9. Alterações nestes termos'])

T['it'] = terms("Termini d'uso", "{b} (pubblicata anche come Teeth Apart, Farkında e con altri nomi locali) · In vigore dal 7 dicembre 2026",
 f"Scaricando o usando l'app accetti questi termini. Se non sei d'accordo, non usare l'app. È fornita da Aydın Coşkunırmak (\"noi\"), contatto {E}.",
 "L'app invia promemoria a orari casuali, ti permette di annotare se stai serrando i denti, rosicchiando le unghie, stando curvo o dimenticando di bere, e mostra gli schemi nelle tue risposte.",
 "<strong>Non è un consiglio medico.</strong> L'app è uno strumento di consapevolezza e abitudini. Non è un dispositivo medico e non diagnostica, cura, guarisce né previene alcuna condizione. I consigli dell'app sono informazioni generali. In caso di dolore alla mascella, usura dei denti, mal di testa, blocco della mascella o altri sintomi, rivolgiti a un dentista o a un medico.",
 '3. Abbonamenti', 'L\'app ha una versione gratuita e un abbonamento a pagamento facoltativo ("Pro") venduto su Google Play come piano settimanale o annuale. La versione gratuita ti permette di seguire fino a 2 abitudini con fino a 6 promemoria al giorno. Pro aggiunge tutte le abitudini, tutte le statistiche, fino a 12 promemoria al giorno e l\'esportazione in CSV.',
 ["I prezzi sono mostrati nell'app e su Google Play prima dell'acquisto.", 'La prova gratuita, se offerta, diventa un abbonamento a pagamento se non la disdici prima della scadenza.', "Gli abbonamenti si rinnovano automaticamente fino alla disdetta. Puoi disdire quando vuoi in Google Play → Pagamenti e abbonamenti → Abbonamenti; l'accesso resta attivo fino alla fine del periodo pagato.", 'Pagamenti e rimborsi sono gestiti da Google Play secondo le sue norme.'],
 "Puoi usare l'app per scopi personali e non commerciali. Non puoi copiarla, modificarla, decompilarla o ridistribuirla, salvo quanto consentito dalla legge.",
 "L'app, il design, i testi, le icone e i suoni appartengono a noi o ai nostri licenzianti. Questi termini non ti trasferiscono alcuna proprietà.",
 "Possiamo aggiornare, modificare o interrompere l'app o qualsiasi funzione. Poiché i tuoi dati sono solo sul dispositivo, non possiamo recuperarli se vanno persi; puoi esportarli dall'app in qualsiasi momento.",
 "Nei limiti consentiti dalla legge, l'app è fornita \"così com'è\", senza garanzie. Non siamo responsabili di danni indiretti derivanti dall'uso. Nulla limita i diritti dei consumatori non derogabili per legge.",
 'Questi termini sono regolati dalla legge della Repubblica di Turchia, fatte salve le norme inderogabili a tutela dei consumatori del tuo paese di residenza.',
 'Possiamo aggiornare questi termini. La versione in vigore è sempre disponibile su questa pagina con la sua data.',
 ['1. Accettazione', "2. Cos'è l'app", '4. Uso consentito', '5. Proprietà intellettuale', '6. Disponibilità e modifiche', '7. Esclusione e limitazione di responsabilità', '8. Legge applicabile', '9. Modifiche ai termini'])

T['ja'] = terms('利用規約', '{b}(Teeth Apart、Farkında などの名称でも公開)· 2026年12月7日施行',
 f'本アプリをダウンロードまたは利用することで、本規約に同意したものとみなします。同意いただけない場合はご利用をお控えください。提供者:Aydın Coşkunırmak(以下「当方」)、連絡先 {E}',
 '本アプリはランダムな時間にリマインダーを送り、歯の食いしばり、爪かみ、猫背、水分不足を記録し、ご自身の回答の傾向を表示します。',
 '<strong>医療上の助言ではありません。</strong>本アプリは気づきと習慣のためのツールであり、医療機器ではありません。いかなる疾患の診断、治療、治癒、予防も目的としていません。アプリ内のヒントは一般的な情報です。あごの痛み、歯のすり減り、頭痛、口が開きにくいなどの症状がある場合は、歯科医または医師に相談してください。',
 '3. サブスクリプション', 'アプリには無料版と、Google Play で週間プランまたは年間プランとして販売される任意の有料サブスクリプション(「Pro」)があります。無料版では最大2つの習慣を1日最大6回のリマインダーで記録できます。Pro では、すべての習慣、すべての分析、1日最大12回のリマインダー、CSV書き出しが使えます。',
 ['価格は購入前にアプリ内と Google Play に表示されます。', '無料トライアル(提供する場合)は、終了前に解約しない限り有料サブスクリプションに移行します。', 'サブスクリプションは解約するまで自動更新されます。Google Play → お支払いと定期購入 → 定期購入 からいつでも解約でき、支払済み期間の終了まで利用できます。', '支払いと返金は Google Play の規定に従って処理されます。'],
 '本アプリは個人的かつ非商用の目的で利用できます。法律で認められる場合を除き、複製、改変、リバースエンジニアリング、再配布はできません。',
 '本アプリ、そのデザイン、テキスト、アイコン、サウンドは当方またはライセンサーに帰属します。本規約により所有権が移転することはありません。',
 '当方はアプリや機能を更新、変更、終了することがあります。データは端末内にのみ保存されるため、失われた場合に当方が復元することはできません。アプリからいつでもエクスポートできます。',
 '法律で認められる範囲で、本アプリは現状有姿で提供され、いかなる保証もありません。利用に起因する間接的・派生的な損害について当方は責任を負いません。法律上制限できない消費者の権利を制限するものではありません。',
 '本規約はトルコ共和国法に準拠します。ただし、居住国の強行的な消費者保護法規の適用を妨げません。',
 '当方は本規約を更新することがあります。最新版は施行日とともに常にこのページに掲載されます。',
 ['1. 同意', '2. 本アプリについて', '4. 利用条件', '5. 知的財産', '6. 提供と変更', '7. 免責と責任の制限', '8. 準拠法', '9. 規約の変更'])

T['ko'] = terms('이용약관', '{b} (Teeth Apart, Farkında 등 다른 이름으로도 출시) · 2026년 12월 7일 시행',
 f'앱을 다운로드하거나 사용하면 본 약관에 동의하는 것으로 봅니다. 동의하지 않는 경우 앱을 사용하지 마세요. 제공자: Aydın Coşkunırmak("당사"), 문의 {E}',
 '이 앱은 무작위 시간에 알림을 보내 이를 악무는지, 손톱을 뜯는지, 구부정하게 앉았는지, 물 마시기를 잊었는지 기록하게 하고, 사용자의 응답에서 나타나는 패턴을 보여줍니다.',
 '<strong>의학적 조언이 아닙니다.</strong> 이 앱은 알아차림과 습관을 위한 도구이며 의료기기가 아닙니다. 어떤 질환도 진단, 치료, 완치, 예방하지 않습니다. 앱의 팁은 일반 정보입니다. 턱 통증, 치아 마모, 두통, 턱 걸림 등의 증상이 있으면 치과 의사나 의사와 상담하세요.',
 '3. 구독', '앱에는 무료 버전과, Google Play에서 주간 또는 연간 요금제로 판매되는 선택형 유료 구독("Pro")이 있습니다. 무료 버전에서는 최대 2개의 습관을 하루 최대 6회 알림으로 기록할 수 있습니다. Pro는 모든 습관, 전체 분석, 하루 최대 12회 알림, CSV 내보내기를 제공합니다.',
 ['가격은 구매 전에 앱과 Google Play에 표시됩니다.', '무료 체험(제공되는 경우)은 종료 전에 해지하지 않으면 유료 구독으로 전환됩니다.', '구독은 해지할 때까지 자동 갱신됩니다. Google Play → 결제 및 정기 결제 → 정기 결제에서 언제든 해지할 수 있으며, 결제한 기간이 끝날 때까지 이용할 수 있습니다.', '결제와 환불은 Google Play 정책에 따라 처리됩니다.'],
 '앱은 개인적·비상업적 목적으로 사용할 수 있습니다. 법이 허용하는 경우를 제외하고 복제, 수정, 리버스 엔지니어링, 재배포할 수 없습니다.',
 '앱과 그 디자인, 텍스트, 아이콘, 사운드는 당사 또는 라이선스 제공자에게 귀속됩니다. 본 약관은 소유권을 이전하지 않습니다.',
 '당사는 앱이나 기능을 업데이트, 변경, 중단할 수 있습니다. 데이터는 기기에만 저장되므로 분실 시 당사가 복구할 수 없습니다. 언제든 앱에서 내보낼 수 있습니다.',
 '법이 허용하는 범위에서 앱은 "있는 그대로" 보증 없이 제공됩니다. 사용으로 인한 간접적·결과적 손해에 대해 당사는 책임지지 않습니다. 법률상 제한할 수 없는 소비자 권리는 제한되지 않습니다.',
 '본 약관은 튀르키예 공화국 법률을 따릅니다. 단, 거주 국가의 강행적 소비자 보호 규정은 그대로 적용됩니다.',
 '당사는 본 약관을 업데이트할 수 있습니다. 최신 버전은 시행일과 함께 항상 이 페이지에 게시됩니다.',
 ['1. 동의', '2. 앱 소개', '4. 허용되는 사용', '5. 지식재산권', '6. 제공 및 변경', '7. 면책 및 책임 제한', '8. 준거법', '9. 약관 변경'])

T['zh'] = terms('使用條款', '{b}(亦以 Teeth Apart、Farkında 等名稱發行)· 自 2026 年 12 月 7 日起生效',
 f'下載或使用本 App 即表示你同意本條款。若不同意,請勿使用本 App。提供者:Aydın Coşkunırmak(以下稱「我們」),聯絡方式 {E}',
 '本 App 會在隨機時間發送提醒,讓你記錄自己是否咬牙、咬指甲、駝背或忘了喝水,並顯示你自己回答中的模式。',
 '<strong>非醫療建議。</strong>本 App 是提升覺察與培養習慣的工具,並非醫療器材,不會診斷、治療、治癒或預防任何疾病。App 中的提示屬於一般資訊。若有下顎疼痛、牙齒磨損、頭痛、下顎卡住或其他症狀,請諮詢牙醫或醫師。',
 '3. 訂閱', '本 App 提供免費版,以及透過 Google Play 以週方案或年方案銷售的選購付費訂閱(「Pro」)。免費版可追蹤最多 2 個習慣,每天最多 6 次提醒。Pro 提供所有習慣、完整分析、每天最多 12 次提醒,以及 CSV 匯出。',
 ['購買前,價格會顯示在 App 與 Google Play 中。', '免費試用(如有提供)若未在結束前取消,將轉為付費訂閱。', '訂閱會自動續訂直到取消。你可以隨時在 Google Play → 付款和訂閱 → 訂閱 中取消,使用權限持續到已付費期間結束。', '付款與退款由 Google Play 依其政策處理。'],
 '你可以將本 App 用於個人、非商業用途。除法律允許外,不得複製、修改、反向工程或再散布本 App。',
 '本 App 及其設計、文字、圖示與音效歸我們或授權人所有。本條款不會將任何所有權轉移給你。',
 '我們可能更新、變更或終止本 App 或任何功能。由於資料只存在你的裝置上,遺失時我們無法復原;你可以隨時從 App 匯出資料。',
 '在法律允許的範圍內,本 App 以「現狀」提供,不附任何保證。對於因使用而產生的間接或衍生損害,我們不負責任。本條款不限制依法不得限制的消費者權利。',
 '本條款受土耳其共和國法律管轄,但不影響你居住國家的強制性消費者保護規定。',
 '我們可能更新本條款。最新版本與生效日期將隨時公布於本頁。',
 ['1. 同意', '2. 本 App 的用途', '4. 允許的使用方式', '5. 智慧財產權', '6. 服務提供與變更', '7. 免責聲明與責任限制', '8. 準據法', '9. 條款變更'])

T['hi'] = terms('उपयोग की शर्तें', '{b} (Teeth Apart, Farkında और अन्य स्थानीय नामों से भी प्रकाशित) · 7 दिसंबर 2026 से प्रभावी',
 f'ऐप डाउनलोड या इस्तेमाल करके आप इन शर्तों से सहमत होते हैं। सहमत न हों तो कृपया ऐप इस्तेमाल न करें। प्रदाता: Aydın Coşkunırmak ("हम"), संपर्क {E}',
 'यह ऐप रैंडम समय पर रिमाइंडर भेजता है, आपको दर्ज करने देता है कि आप दांत भींच रहे हैं, नाखून चबा रहे हैं, झुककर बैठे हैं या पानी पीना भूल गए हैं, और आपके अपने जवाबों में पैटर्न दिखाता है।',
 '<strong>यह चिकित्सा सलाह नहीं है।</strong> यह ऐप जागरूकता और आदतों का साधन है, कोई चिकित्सा उपकरण नहीं। यह किसी बीमारी का निदान, इलाज, रोकथाम या उपचार नहीं करता। ऐप के सुझाव सामान्य जानकारी हैं। जबड़े में दर्द, दांतों का घिसना, सिरदर्द, जबड़ा अटकना या कोई अन्य लक्षण हो तो दंत चिकित्सक या डॉक्टर से मिलें।',
 '3. सब्सक्रिप्शन', 'ऐप का एक मुफ़्त वर्ज़न है और एक वैकल्पिक पेड सब्सक्रिप्शन ("Pro") है, जो Google Play पर साप्ताहिक या सालाना प्लान के रूप में बिकता है। मुफ़्त वर्ज़न में आप दिन में अधिकतम 6 रिमाइंडर के साथ अधिकतम 2 आदतें ट्रैक कर सकते हैं। Pro में सभी आदतें, पूरी इनसाइट्स, दिन में 12 तक रिमाइंडर और CSV एक्सपोर्ट मिलता है।',
 ['कीमतें खरीदने से पहले ऐप और Google Play में दिखाई जाती हैं।', 'फ़्री ट्रायल (यदि हो) खत्म होने से पहले रद्द न करने पर पेड सब्सक्रिप्शन में बदल जाता है।', 'सब्सक्रिप्शन रद्द करने तक अपने आप रिन्यू होता है। Google Play → भुगतान और सदस्यताएँ → सदस्यताएँ में कभी भी रद्द करें; भुगतान की गई अवधि के अंत तक एक्सेस बना रहता है।', 'भुगतान और रिफ़ंड Google Play अपनी नीतियों के अनुसार संभालता है।'],
 'आप ऐप को निजी, गैर-व्यावसायिक उद्देश्यों के लिए इस्तेमाल कर सकते हैं। कानून द्वारा अनुमति के अलावा आप इसे कॉपी, संशोधित, रिवर्स-इंजीनियर या फिर से वितरित नहीं कर सकते।',
 'ऐप, उसका डिज़ाइन, टेक्स्ट, आइकन और ध्वनियाँ हमारी या हमारे लाइसेंसदाताओं की हैं। ये शर्तें आपको कोई स्वामित्व नहीं देतीं।',
 'हम ऐप या किसी फ़ीचर को अपडेट, बदल या बंद कर सकते हैं। आपका डेटा केवल आपके डिवाइस पर है, इसलिए खो जाने पर हम उसे वापस नहीं ला सकते; आप इसे कभी भी ऐप से एक्सपोर्ट कर सकते हैं।',
 'कानून की अनुमति की सीमा तक ऐप "जैसा है" बिना किसी वारंटी के दिया जाता है। इस्तेमाल से होने वाले अप्रत्यक्ष नुकसान के लिए हम ज़िम्मेदार नहीं हैं। कानून द्वारा अनिवार्य उपभोक्ता अधिकार सीमित नहीं होते।',
 'ये शर्तें तुर्किये गणराज्य के कानूनों के अधीन हैं; आपके देश के अनिवार्य उपभोक्ता संरक्षण नियम लागू रहते हैं।',
 'हम इन शर्तों को अपडेट कर सकते हैं। मौजूदा संस्करण तारीख के साथ हमेशा इस पेज पर उपलब्ध रहता है।',
 ['1. स्वीकृति', '2. ऐप क्या है', '4. स्वीकार्य उपयोग', '5. बौद्धिक संपदा', '6. उपलब्धता और बदलाव', '7. अस्वीकरण और दायित्व की सीमा', '8. लागू कानून', '9. शर्तों में बदलाव'])

T['ar'] = terms('شروط الاستخدام', '{b} (يُنشر أيضًا باسم Teeth Apart وFarkında وأسماء محلية أخرى) · سارية اعتبارًا من 7 ديسمبر 2026',
 f'بتنزيل التطبيق أو استخدامه فإنك توافق على هذه الشروط. إن لم توافق فلا تستخدم التطبيق. يقدّمه Aydın Coşkunırmak («نحن»)، للتواصل: {E}',
 'يرسل التطبيق تذكيرات في أوقات عشوائية، ويتيح لك تسجيل ما إذا كنت تشد أسنانك أو تقضم أظافرك أو تنحني في جلستك أو تنسى شرب الماء، ويعرض الأنماط في إجاباتك.',
 '<strong>ليس نصيحة طبية.</strong> التطبيق أداة للوعي والعادات وليس جهازًا طبيًا، ولا يشخّص أي حالة أو يعالجها أو يشفيها أو يمنعها. النصائح فيه معلومات عامة. إذا كنت تعاني ألمًا في الفك أو تآكلًا في الأسنان أو صداعًا أو تيبّسًا في الفك أو أي عرض آخر فاستشر طبيب أسنان أو طبيبًا.',
 '3. الاشتراكات', 'للتطبيق نسخة مجانية واشتراك مدفوع اختياري («Pro») يُباع عبر Google Play بخطة أسبوعية أو سنوية. تتيح لك النسخة المجانية متابعة عادتين كحد أقصى مع 6 تذكيرات يوميًا كحد أقصى. ويضيف Pro جميع العادات والتحليلات الكاملة وما يصل إلى 12 تذكيرًا يوميًا والتصدير بصيغة CSV.',
 ['تُعرض الأسعار في التطبيق وفي Google Play قبل الشراء.', 'تتحول الفترة التجريبية المجانية (إن وُجدت) إلى اشتراك مدفوع ما لم تُلغِها قبل انتهائها.', 'يتجدد الاشتراك تلقائيًا حتى إلغائه. يمكنك الإلغاء في أي وقت من Google Play ← الدفعات والاشتراكات ← الاشتراكات، ويستمر الوصول حتى نهاية الفترة المدفوعة.', 'يتولى Google Play المدفوعات والمبالغ المستردة وفق سياساته.'],
 'يمكنك استخدام التطبيق لأغراض شخصية غير تجارية، ولا يجوز نسخه أو تعديله أو إجراء هندسة عكسية له أو إعادة توزيعه إلا بما يسمح به القانون.',
 'التطبيق وتصميمه ونصوصه وأيقوناته وأصواته ملك لنا أو للجهات المرخِّصة لنا، ولا تنقل هذه الشروط إليك أي ملكية.',
 'قد نحدّث التطبيق أو أي ميزة فيه أو نغيّرها أو نوقفها. ولأن بياناتك موجودة على جهازك فقط، لا يمكننا استعادتها إن فُقدت؛ ويمكنك تصديرها من التطبيق في أي وقت.',
 'في الحدود التي يسمح بها القانون، يُقدَّم التطبيق «كما هو» دون أي ضمانات، ولا نتحمل مسؤولية الأضرار غير المباشرة الناتجة عن استخدامه. ولا يقيّد شيء من ذلك حقوق المستهلك التي لا يجوز تقييدها قانونًا.',
 'تخضع هذه الشروط لقوانين الجمهورية التركية، دون الإخلال بقواعد حماية المستهلك الإلزامية في بلد إقامتك.',
 'قد نحدّث هذه الشروط، وتتوفر النسخة السارية دائمًا في هذه الصفحة مع تاريخها.',
 ['1. القبول', '2. ما هو التطبيق', '4. الاستخدام المسموح', '5. الملكية الفكرية', '6. التوفر والتغييرات', '7. إخلاء المسؤولية وحدودها', '8. القانون الواجب التطبيق', '9. تغييرات الشروط'])

def render(lang, d):
    name, brand, dr = LANGS[lang]
    out = [f'<section data-lang="{lang}" dir="{dr}" lang="{lang}">', f'<h1>{d["title"]}</h1>', f'<p class="meta">{d["meta"].format(b=brand)}</p>']
    if 'box' in d: out.append(f'<div class="box">{d["box"]}</div>')
    for h, blocks in d['s']:
        if h == 'BOX':
            out.append(f'<div class="box" style="margin-top:24px">{blocks[0]}</div>'); continue
        out.append(f'<h2>{h}</h2>')
        for b in blocks:
            out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in b) + '</ul>' if isinstance(b, list) else f'<p>{b}</p>')
    out.append('</section>')
    return '\n'.join(out)

def apply(path, data, titles):
    s = pathlib.Path(path).read_text(encoding='utf-8')
    s = re.sub(r'\n<section data-lang="(?!en"|tr")[a-z]+".*?</section>', '', s, flags=re.S)  # yeniden çalıştırılabilir
    s = s.replace('</main>', '\n'.join(render(l, data[l]) for l in LANGS) + '\n</main>', 1)
    tabs = '<a href="?lang=en" data-tab="en">English</a><a href="?lang=tr" data-tab="tr">Türkçe</a>' + ''.join(f'<a href="?lang={l}" data-tab="{l}">{LANGS[l][0]}</a>' for l in LANGS)
    s = re.sub(r'<nav class="tabs">.*?</nav>', f'<nav class="tabs">{tabs}</nav>', s, flags=re.S)
    s = s.replace('.tabs{display:flex;gap:6px;margin:0 0 28px}', '.tabs{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 28px}')
    s = re.sub(r"if\(l==='tr'\)document\.title='[^']*';", "const T=" + json.dumps(titles, ensure_ascii=False) + ";if(T[l])document.title=T[l];", s)
    pathlib.Path(path).write_text(s, encoding='utf-8')

apply('privacy.html', P, {'tr': 'Gizlilik Politikası · Farkında', **{l: P[l]['title'] + ' · ' + LANGS[l][1] for l in LANGS}})
apply('terms.html', T, {'tr': 'Kullanım Koşulları · Farkında', **{l: T[l]['title'] + ' · ' + LANGS[l][1] for l in LANGS}})
print('ok')
