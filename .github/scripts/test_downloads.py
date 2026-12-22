import unittest

from downloads import RELEASES, update


def entry(name):
    url = RELEASES + name.lower() + "-v1.0.0.1/" + name + ".zip"
    return dict(InternalName=name, AssemblyVersion="1.0.0.1", DownloadLinkInstall=url,
                DownloadLinkUpdate=url, LastUpdate="123")


def release(name, version, asset_id, count):
    return dict(tag_name=name.lower() + "-v" + version, draft=False, assets=[
        dict(name=name + ".zip", id=asset_id, state="uploaded", download_count=count),
        dict(name="icon.png", id=100 + asset_id, state="uploaded", download_count=999)])


class DownloadTests(unittest.TestCase):
    def test_channels_pages_and_plugins(self):
        rows = [entry("One"), entry("Two")]
        rows[0].update(TestingAssemblyVersion="1.1.0.2",
                       DownloadLinkTesting=RELEASES + "one-v1.1.0.2/One.zip")
        first = release("One", "1.0.0.1", 1, 4)
        draft = release("One", "1.2.0.3", 4, 200)
        draft["draft"] = True
        pages = [[first, draft], [first, release("Two", "1.0.0.1", 2, 0),
                                   release("One", "1.1.0.2", 3, 5)]]
        self.assertTrue(update(rows, pages))
        self.assertEqual([r["DownloadCount"] for r in rows], [9, 0])
        self.assertTrue(all(r["LastUpdate"] == "123" for r in rows))
        self.assertFalse(update(rows, pages))

    def test_reject_incomplete_or_lower_counts(self):
        row = dict(entry("One"), DownloadCount=7)
        with self.assertRaises(ValueError):
            update([row], [[]])
        with self.assertRaises(ValueError):
            update([row], [[release("One", "1.0.0.1", 1, 6)]])
        self.assertEqual(row["DownloadCount"], 7)


if __name__ == "__main__":
    unittest.main()
