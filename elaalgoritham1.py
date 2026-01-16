class s1:
    print("jjj")

    def ELA(pt):
        from PIL import Image, ImageChops
        import imageio
        TEMP = 'e://temp.jpg'
        SCALE = 10

        ORIG = pt
        original = Image.open(ORIG)
        original.save(TEMP, quality=90)
        temporary = Image.open(TEMP)

        diff = ImageChops.difference(original, temporary)
        d = diff.load()
        WIDTH, HEIGHT = diff.size
        for x in range(WIDTH):
            for y in range(HEIGHT):
                d[x, y] = tuple(k * SCALE for k in d[x, y])

        diff.show()
        print("jjjj")
        print(d)

        print(type(d))
        print(type(diff))
        im1 = diff.save('C://Users//user//PycharmProjects//FakeImageDetection//static//zz.jpg')
