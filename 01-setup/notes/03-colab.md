---
title: "Zero-install: Google Colab"
---

[Google Colab](https://colab.research.google.com/) runs Jupyter notebooks in your browser, on Google's computers. Nothing to install. All you need is a Google account.

**Good for:** your first day, a quick test, or a computer where you cannot install software.
**Not good for:** your everyday research. Files live in Google Drive, sessions time out, you need the internet, and you cannot easily use your own environment.

## Open a lesson notebook in Colab

Every notebook page on this site has an **Open in Colab** link on its module page. You can also:

1. Go to [colab.research.google.com](https://colab.research.google.com/) and choose **File → Open notebook → GitHub**.
2. Paste `FluidSedDynamics/getting-started-with-python` and pick a notebook.
3. Click **Copy to Drive** so that your changes are saved. The copy goes in a `Colab Notebooks` folder in your Google Drive.

## Using data files in Colab

Notebooks that read data files (such as `NewRiver_1year_15minQ.csv`) need the file next to them. In Colab, either:

- click the **folder icon** on the left and upload the file (it disappears when the session ends), or
- mount your Google Drive:

  ```python
  from google.colab import drive
  drive.mount('/content/drive')
  data = pd.read_csv('/content/drive/MyDrive/path/to/file.csv')
  ```

```{note}
Code like `from google.colab import ...` only works in Colab. Delete those lines when you move a notebook to your own computer.
```

Once you are comfortable, [set up your own computer](01-uv-and-vscode.md).
