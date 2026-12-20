# ステージの投稿方法

[English](CONTRIBUTING.md) · [遊べるサンプル](community/README.md) · [記号と部品の一覧](kit/README.md)

GitHubでこのリポジトリをForkし、自分のForkをクローンします。リポジトリ直下でGitとPython 3.10以上を使います。追加パッケージは不要です。環境によっては `python` を `python3` に置き換えてください。

### 1. ひな形を作る

```sh
git switch -c stage/river-bend
python kit/stage.py new crate river-bend
```

Time Riftなら2行目は `python kit/stage.py new rift river-bend` です。名前は未使用の英小文字で始め、数字と単独のハイフンを含む40文字以内にします。以下の例の `river-bend` は選んだ名前に置き換えます。

### 2. 地図を描く

`community/river-bend/stage.txt` を編集します。Crate Crossingは `M` がネズミ、`G` がチーズ、`B` が箱、`~` が水、`L` が下向きレーザー、`#` が壁、`.` が床です。Time Riftは夜と昼を `---` で区切り、島 `o` の間に橋 `-` や `|` を描きます。橋のない場所は `.` です。

### 3. 生成して検証する

```sh
python kit/stage.py build
python kit/stage.py check
python -m unittest discover -s kit/tests -v
```

最短手順が表示されます。変更するたびにこの3行を実行します。生成されたREADMEや画像は直接編集しません。

### 4. Forkで遊んでからPRを出す

```sh
git add community/river-bend community/README.md
git diff --cached --stat
git commit -m "Add River Bend"
git push -u origin stage/river-bend
```

Forkで作業ブランチを開き、ステージのREADMEからクリア、寄り道、リセット、再プレイを試してください。Time Riftでは昼夜を往復します。投稿版は2枚のMarkdownで時代を切り替えるので、Git履歴の操作は不要です。

本家の `main` 宛てにPRを作り、プレビューのリンクを添えます。一覧で競合したら両方のステージを残して再生成してください。[MITライセンス](LICENSE)で公開できる作品だけを投稿してください。投稿内容にもMITが適用されます。
